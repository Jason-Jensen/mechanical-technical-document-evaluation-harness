"""Finalize control, truth, scenario, derivative, and hash artifacts for P6.1."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import shutil
import subprocess
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
CASE_ROOT = (
    REPO_ROOT
    / "benchmarks"
    / "package_assurance"
    / "development"
    / "jensen_guarded_drive_v1"
)
SOURCE_DIR = CASE_ROOT / "source"
PACKAGE_DIR = CASE_ROOT / "package"
CONTROL_DIR = PACKAGE_DIR / "files" / "control"
DRAWING_DIR = PACKAGE_DIR / "files" / "drawings"
INPUT_DIR = PACKAGE_DIR / "inputs"
AUTHORITY_DIR = PACKAGE_DIR / "authority"
TRUTH_DIR = CASE_ROOT / "truth"
SCENARIO_DIR = CASE_ROOT / "scenarios"
CHANGED_DIR = SCENARIO_DIR / "changed_artifacts"
PROVENANCE_DIR = CASE_ROOT / "provenance"
RENDER_DIR = CASE_ROOT / "renders"
DESIGN_BASIS_PATH = SOURCE_DIR / "design_basis.json"
AUTHORITY_TEMPLATE_PATH = (
    REPO_ROOT
    / "docs"
    / "package_assurance"
    / "authority_map_example_v0.3.0.json"
)


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, indent=2, sort_keys=False) + "\n",
        encoding="utf-8",
    )


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def posix_relative(path: Path, root: Path) -> str:
    return path.resolve().relative_to(root.resolve()).as_posix()


def require_artifacts() -> None:
    required = [
        SOURCE_DIR / "jensen_guarded_drive.FCStd",
        SOURCE_DIR / "jensen_guarded_drive.step",
        CONTROL_DIR / "bom.xlsx",
    ]
    required.extend(
        DRAWING_DIR / f"{drawing_number}.pdf"
        for drawing_number in (
            "JE-GDA-1000",
            "JE-GDA-1101",
            "JE-GDA-1102",
            "JE-GDA-1103",
            "JE-GDA-1104",
            "JE-GDA-1105",
        )
    )
    missing = [path for path in required if not path.is_file() or path.stat().st_size == 0]
    if missing:
        listed = "\n".join(f"- {path}" for path in missing)
        raise FileNotFoundError(f"Required generated artifacts are missing:\n{listed}")


def build_control_files(basis: dict) -> None:
    stale_inputs = [
        INPUT_DIR / "bom.csv",
        INPUT_DIR / "purchased_item_metadata.json",
    ]
    for path in stale_inputs:
        if path.exists():
            path.unlink()

    register_rows = []
    for drawing in basis["drawing_register"]:
        register_rows.append(
            {
                "document_id": drawing["document_id"],
                "drawing_number": drawing["drawing_number"],
                "title": drawing["title"],
                "revision": drawing["revision"],
                "sheet": drawing["sheet"],
                "status": drawing["status"],
                "required_for_release": "true",
                "file_ref_id": drawing["file_ref_id"],
                "file_path": drawing["file_path"],
            }
        )
    write_csv(
        CONTROL_DIR / "document_register.csv",
        [
            "document_id",
            "drawing_number",
            "title",
            "revision",
            "sheet",
            "status",
            "required_for_release",
            "file_ref_id",
            "file_path",
        ],
        register_rows,
    )

    write_csv(
        INPUT_DIR / "drawing_register.csv",
        [
            "document_id",
            "drawing_number",
            "title",
            "revision_id",
            "revision_scheme",
            "document_status",
            "discipline",
            "owner",
            "required_for_release",
            "file_ref_id",
        ],
        [
            {
                "document_id": drawing["document_id"],
                "drawing_number": drawing["drawing_number"],
                "title": drawing["title"],
                "revision_id": drawing["revision"],
                "revision_scheme": "alpha_upper",
                "document_status": "issued_for_demonstrator_review",
                "discipline": "mechanical",
                "owner": "jensen_engineering",
                "required_for_release": "true",
                "file_ref_id": drawing["file_ref_id"],
            }
            for drawing in basis["drawing_register"]
        ],
    )

    current_history = [
        {
            "drawing_number": drawing["drawing_number"],
            "revision": drawing["revision"],
            "date": basis["created_date"],
            "description": "CURRENT DEMONSTRATOR RELEASE",
            "status": "CURRENT",
        }
        for drawing in basis["drawing_register"]
        if drawing["drawing_number"] != "JE-GDA-1000"
    ]
    write_csv(
        CONTROL_DIR / "revision_history.csv",
        ["drawing_number", "revision", "date", "description", "status"],
        basis["revision_history"] + current_history,
    )

    revision_rows = []
    assembly_history = {
        record["revision"]: record for record in basis["revision_history"]
    }
    for drawing in basis["drawing_register"]:
        current_revision = drawing["revision"]
        revisions = [
            chr(code)
            for code in range(ord("A"), ord(current_revision) + 1)
        ]
        for sequence_index, revision in enumerate(revisions, 1):
            is_current = revision == current_revision
            history = assembly_history.get(revision, {})
            revision_rows.append(
                {
                    "revision_record_id": (
                        f"REVREC-{drawing['drawing_number'][3:]}-{revision}"
                    ),
                    "document_id": drawing["document_id"],
                    "owner_identifier_type": "drawing_number",
                    "owner_identifier": drawing["drawing_number"],
                    "revision_id": revision,
                    "revision_scheme": "alpha_upper",
                    "sequence_index": sequence_index,
                    "revision_status": (
                        "current" if is_current else "superseded"
                    ),
                    "release_status": (
                        "issued_for_demonstrator_review"
                        if is_current
                        else "issued"
                    ),
                    "effective_date": history.get(
                        "date",
                        basis["created_date"],
                    ),
                }
            )
    for control_id in ("INDEX", "BOM", "REV"):
        revision_rows.append(
            {
                "revision_record_id": f"REVREC-GDA-{control_id}-1",
                "document_id": f"DOC-GDA-{control_id}",
                "owner_identifier_type": "document_id",
                "owner_identifier": f"DOC-GDA-{control_id}",
                "revision_id": "1",
                "revision_scheme": "numeric_integer",
                "sequence_index": 1,
                "revision_status": "current",
                "release_status": "issued_for_demonstrator_review",
                "effective_date": basis["created_date"],
            }
        )
    write_csv(
        INPUT_DIR / "revision_history.csv",
        [
            "revision_record_id",
            "document_id",
            "owner_identifier_type",
            "owner_identifier",
            "revision_id",
            "revision_scheme",
            "sequence_index",
            "revision_status",
            "release_status",
            "effective_date",
        ],
        revision_rows,
    )

    bom_rows = []
    for item in basis["bom"]:
        drawing_reference = item["drawing_reference"].split(" / ", maxsplit=1)[0]
        if drawing_reference == "REFERENCE ONLY":
            drawing_reference = "JE-GDA-1000"
        bom_rows.append(
            {
                "item_id": item["item_id"],
                "equipment_tag": f"GDA-ITEM-{item['item']:03d}",
                "item_type": item["item_type"],
                "description": item["description"],
                "quantity": item["quantity"],
                "quantity_unit": "EA",
                "part_or_material_id": item["part_number"],
                "drawing_number": drawing_reference,
                "datasheet_id": "",
                "specification_id": "",
                "required_for_release": "true",
                "item_number": item["item"],
                "part_number": item["part_number"],
                "material_or_specification": item["material_or_specification"],
                "assembly_revision": "C",
                "status": "RELEASED FOR DEMONSTRATOR",
            }
        )
    write_csv(
        INPUT_DIR / "bom_or_equipment_list.csv",
        [
            "item_id",
            "equipment_tag",
            "item_type",
            "description",
            "quantity",
            "quantity_unit",
            "part_or_material_id",
            "drawing_number",
            "datasheet_id",
            "specification_id",
            "required_for_release",
            "item_number",
            "part_number",
            "material_or_specification",
            "assembly_revision",
            "status",
        ],
        bom_rows,
    )

    detail_item_by_drawing = {
        "JE-GDA-1101": 1,
        "JE-GDA-1102": 2,
        "JE-GDA-1103": 3,
        "JE-GDA-1104": 8,
        "JE-GDA-1105": 9,
    }
    all_equipment_tags = [
        f"GDA-ITEM-{item['item']:03d}" for item in basis["bom"]
    ]
    drawing_metadata = {
        "schema_version": "0.3.0-fixture-example",
        "source_type": "drawing_metadata",
        "records": [
            {
                "record_id": f"DWMETA-{drawing['drawing_number'][3:]}",
                "document_id": drawing["document_id"],
                "drawing_number": drawing["drawing_number"],
                "title": drawing["title"],
                "revision_id": drawing["revision"],
                "revision_scheme": "alpha_upper",
                "document_status": "issued_for_demonstrator_review",
                "discipline": "mechanical",
                "owner": "jensen_engineering",
                "equipment_tags": (
                    all_equipment_tags
                    if drawing["drawing_number"] == "JE-GDA-1000"
                    else [
                        (
                            "GDA-ITEM-"
                            f"{detail_item_by_drawing[drawing['drawing_number']]:03d}"
                        )
                    ]
                ),
                "required_for_release": True,
                "file_ref_id": drawing["file_ref_id"],
                "sheet": drawing["sheet"],
                "sheet_size": drawing["sheet_size"],
                "scale": drawing["scale"],
                "file_path": drawing["file_path"],
                "title_block_fields": {
                    "drawing_number": drawing["drawing_number"],
                    "revision": drawing["revision"],
                    "sheet": drawing["sheet"],
                    "title": drawing["title"].upper(),
                    "status": "DEMONSTRATOR RELEASE",
                    "restriction": "SYNTHETIC - NOT FOR FABRICATION",
                },
            }
            for drawing in basis["drawing_register"]
        ],
    }
    write_json(INPUT_DIR / "drawing_metadata.json", drawing_metadata)

    purchased_items = [
        item
        for item in basis["bom"]
        if item["item_type"] in {"purchased", "hardware"}
    ]
    purchased_metadata = {
        "schema_version": "0.3.0-fixture-example",
        "source_type": "datasheet_spec_metadata",
        "datasheets": [],
        "specifications": [],
        "synthetic_purchased_item_note": (
            "Synthetic purchased-item and hardware metadata used in place of "
            "vendor datasheets or controlled specifications."
        ),
        "external_datasheets_present": False,
        "external_specifications_present": False,
        "items": [
            {
                "item_id": item["item_id"],
                "part_number": item["part_number"],
                "description": item["description"],
                "quantity": item["quantity"],
                "item_type": item["item_type"],
                "declared_value": item["material_or_specification"],
                "rights_basis": "self-authored synthetic catalog-style value",
            }
            for item in purchased_items
        ],
    }
    write_json(INPUT_DIR / "datasheet_spec_metadata.json", purchased_metadata)


def build_authority_map(basis: dict) -> dict:
    authority = load_json(AUTHORITY_TEMPLATE_PATH)
    authority["example_id"] = "jensen_guarded_drive_authority_map_v1"
    authority["review_status"] = "author_reviewed_pending_owner_acceptance"
    authority["applies_to"] = basis["package_id"]
    authority["note"] = (
        "Package-specific extension of the accepted v0.3.0 authority model for "
        "the self-authored guarded-drive development demonstrator. It is not a "
        "universal engineering hierarchy."
    )
    authority["package_scope"]["package_scoped_identifiers"].extend(
        ["item_number", "part_number"]
    )
    authority["rules"].extend(
        [
            {
                "rule_id": "AUTH-GDA-ITEM-001",
                "field": "assembly.balloon_reciprocity",
                "authoritative_source": "bom_or_equipment_list",
                "secondary_sources": ["drawing_metadata"],
                "required_for_release": True,
                "agreement_rule": (
                    "Each BOM item resolves to one accepted assembly balloon, "
                    "and each accepted assembly balloon resolves to one BOM item."
                ),
                "normalization_profile": "canonical_identifier_v1",
                "on_missing_authority": "missing_authoritative_information",
                "on_missing_value": "automatic_fail",
                "on_conflict": "automatic_fail",
                "release_hold_on_conflict": True,
                "review_owner": "mechanical_engineering",
            },
            {
                "rule_id": "AUTH-GDA-MAT-001",
                "field": "fabricated_item.material",
                "authoritative_source": "bom_or_equipment_list",
                "secondary_sources": ["drawing_metadata"],
                "required_for_release": True,
                "agreement_rule": (
                    "The detail-drawing material observation must match the "
                    "controlled BOM material value."
                ),
                "normalization_profile": "display_text_v1",
                "on_missing_authority": "missing_authoritative_information",
                "on_missing_value": "automatic_fail",
                "on_conflict": "automatic_fail",
                "release_hold_on_conflict": True,
                "review_owner": "mechanical_engineering",
            },
            {
                "rule_id": "AUTH-GDA-FAST-001",
                "field": "hardware.size_and_quantity",
                "authoritative_source": "bom_or_equipment_list",
                "secondary_sources": ["drawing_metadata"],
                "required_for_release": True,
                "agreement_rule": (
                    "Hardware identifier, size, and quantity must agree between "
                    "the controlled BOM and drawing observations."
                ),
                "normalization_profile": "display_text_v1",
                "on_missing_authority": "missing_authoritative_information",
                "on_missing_value": "automatic_fail",
                "on_conflict": "automatic_fail",
                "release_hold_on_conflict": True,
                "review_owner": "mechanical_engineering",
            },
            {
                "rule_id": "AUTH-GDA-REF-001",
                "field": "fabricated_item.detail_drawing_reference",
                "authoritative_source": "bom_or_equipment_list",
                "secondary_sources": ["drawing_register", "package_manifest"],
                "required_for_release": True,
                "agreement_rule": (
                    "Every fabricated-item detail reference must resolve to a "
                    "registered required drawing file."
                ),
                "normalization_profile": "canonical_identifier_v1",
                "on_missing_authority": "missing_authoritative_information",
                "on_missing_value": "automatic_fail",
                "on_conflict": "automatic_fail",
                "release_hold_on_conflict": True,
                "review_owner": "document_control",
            },
            {
                "rule_id": "AUTH-GDA-EVID-001",
                "field": "visual_evidence.readability",
                "authoritative_source": "drawing_metadata",
                "secondary_sources": ["package_manifest"],
                "required_for_release": True,
                "agreement_rule": (
                    "A required field or relationship must not be asserted when "
                    "its source region is unreadable, ambiguous, or unavailable."
                ),
                "on_missing_authority": "missing_authoritative_information",
                "on_missing_value": "extraction_or_tool_failure",
                "on_conflict": "evaluator_uncertainty",
                "release_hold_on_conflict": True,
                "review_owner": "qualified_human_reviewer",
            },
        ]
    )
    authority["evidence_locator_requirements"]["workbook"] = {
        "required_fields": [
            "source_file",
            "sheet_name",
            "cell_or_range",
            "original_value",
            "normalized_value",
        ],
        "source_file_scope": "package_relative_posix_path",
    }
    authority["evidence_locator_requirements"]["pdf"] = {
        "required_fields": [
            "source_file",
            "page_number",
            "region_id",
            "polygon_normalized_top_left",
            "raw_observation",
            "normalized_value",
            "render_condition",
        ],
        "page_number_base": 1,
        "coordinate_range": [0.0, 1.0],
        "source_file_scope": "package_relative_posix_path",
    }
    authority["human_review_boundaries"] = [
        "The system may identify package conflicts and draft evidence-linked redlines.",
        "A qualified human owns engineering release and disposition.",
        "No design adequacy, guard safety, code, standard, DFM, or fabrication approval is produced.",
    ]
    authority["excluded_claims"] = [
        "engineering sign-off",
        "code or standards compliance",
        "guard safety adequacy",
        "fit for fabrication",
        "complete defect detection",
        "independent assurance",
    ]
    authority["producer_hidden_data"] = [
        "../truth/development_truth.json",
        "../truth/expected_redlines.json",
        "../scenarios/scenario_definitions.json expected outcomes",
        "prior extraction outputs",
        "evaluator traces",
    ]
    return authority


def document_declarations(basis: dict) -> list[dict]:
    declarations = []
    for drawing in basis["drawing_register"]:
        declarations.append(
            {
                "document_id": drawing["document_id"],
                "document_type": "drawing",
                "drawing_number": drawing["drawing_number"],
                "title": drawing["title"],
                "required_for_release": True,
                "current_revision": {
                    "revision_id": drawing["revision"],
                    "scheme": "alpha_upper",
                    "max_letters": 1,
                },
                "file_ref_id": drawing["file_ref_id"],
            }
        )
    declarations.extend(
        [
            {
                "document_id": "DOC-GDA-INDEX",
                "document_type": "register",
                "title": "Jensen Guarded Drive Document Register",
                "required_for_release": True,
                "current_revision": {
                    "revision_id": "1",
                    "scheme": "numeric_integer",
                },
                "file_ref_id": "FILE-GDA-INDEX",
            },
            {
                "document_id": "DOC-GDA-BOM",
                "document_type": "equipment_list",
                "title": "Jensen Guarded Drive Controlled BOM",
                "required_for_release": True,
                "current_revision": {
                    "revision_id": "1",
                    "scheme": "numeric_integer",
                },
                "file_ref_id": "FILE-GDA-BOM",
            },
            {
                "document_id": "DOC-GDA-REV",
                "document_type": "revision_record",
                "title": "Jensen Guarded Drive Revision History",
                "required_for_release": True,
                "current_revision": {
                    "revision_id": "1",
                    "scheme": "numeric_integer",
                },
                "file_ref_id": "FILE-GDA-REV",
            },
        ]
    )
    return declarations


def file_references(basis: dict) -> list[dict]:
    references = [
        {
            "file_ref_id": drawing["file_ref_id"],
            "path": drawing["file_path"],
            "artifact_type": "drawing_pdf",
            "required_for_release": True,
        }
        for drawing in basis["drawing_register"]
    ]
    references.extend(
        [
            {
                "file_ref_id": "FILE-GDA-INDEX",
                "path": "files/control/document_register.csv",
                "artifact_type": "document_register",
                "required_for_release": True,
            },
            {
                "file_ref_id": "FILE-GDA-BOM",
                "path": "files/control/bom.xlsx",
                "artifact_type": "bom_workbook",
                "required_for_release": True,
            },
            {
                "file_ref_id": "FILE-GDA-REV",
                "path": "files/control/revision_history.csv",
                "artifact_type": "revision_history",
                "required_for_release": True,
            },
        ]
    )
    return references


def relationship_declarations(basis: dict) -> list[dict]:
    relationships = []
    for index, declaration in enumerate(document_declarations(basis), 1):
        relationships.append(
            {
                "relationship_id": f"REL-GDA-DOC-FILE-{index:03d}",
                "relationship_type": "document_to_file",
                "source": {
                    "identifier_type": "document_id",
                    "identifier": declaration["document_id"],
                },
                "target": {
                    "identifier_type": "file_ref_id",
                    "identifier": declaration["file_ref_id"],
                },
                "required_for_release": True,
            }
        )
    for item in basis["bom"]:
        relationships.append(
            {
                "relationship_id": f"REL-GDA-ITEM-ASM-{item['item']:03d}",
                "relationship_type": "item_to_drawing",
                "source": {
                    "identifier_type": "item_id",
                    "identifier": item["item_id"],
                },
                "target": {
                    "identifier_type": "drawing_number",
                    "identifier": "JE-GDA-1000",
                },
                "required_for_release": True,
            }
        )
        relationships.append(
            {
                "relationship_id": f"REL-GDA-ITEM-EQUIP-{item['item']:03d}",
                "relationship_type": "item_to_equipment",
                "source": {
                    "identifier_type": "item_id",
                    "identifier": item["item_id"],
                },
                "target": {
                    "identifier_type": "equipment_tag",
                    "identifier": f"GDA-ITEM-{item['item']:03d}",
                },
                "required_for_release": True,
            }
        )
    detail_items = {
        1: "JE-GDA-1101",
        2: "JE-GDA-1102",
        3: "JE-GDA-1103",
        8: "JE-GDA-1104",
        9: "JE-GDA-1105",
    }
    for item_number, drawing_number in detail_items.items():
        item = basis["bom"][item_number - 1]
        relationships.append(
            {
                "relationship_id": f"REL-GDA-ITEM-DETAIL-{item_number:03d}",
                "relationship_type": "item_to_drawing",
                "source": {
                    "identifier_type": "item_id",
                    "identifier": item["item_id"],
                },
                "target": {
                    "identifier_type": "drawing_number",
                    "identifier": drawing_number,
                },
                "required_for_release": True,
            }
        )
        relationships.append(
            {
                "relationship_id": f"REL-GDA-ASM-DETAIL-{item_number:03d}",
                "relationship_type": "drawing_to_drawing_reference",
                "source": {
                    "identifier_type": "drawing_number",
                    "identifier": "JE-GDA-1000",
                },
                "target": {
                    "identifier_type": "drawing_number",
                    "identifier": drawing_number,
                },
                "required_for_release": True,
            }
        )
    return relationships


def build_manifest(basis: dict) -> dict:
    return {
        "schema_version": "0.3.0",
        "package_id": basis["package_id"],
        "package_title": basis["package_title"],
        "created_date": basis["created_date"],
        "synthetic": True,
        "source_inventory": [
            {
                "source_type": "package_manifest",
                "path": "package_manifest.json",
                "format": "json",
                "required_for_release": True,
            },
            {
                "source_type": "drawing_register",
                "path": "inputs/drawing_register.csv",
                "format": "csv",
                "required_for_release": True,
            },
            {
                "source_type": "drawing_metadata",
                "path": "inputs/drawing_metadata.json",
                "format": "json",
                "required_for_release": True,
            },
            {
                "source_type": "bom_or_equipment_list",
                "path": "inputs/bom_or_equipment_list.csv",
                "format": "csv",
                "required_for_release": True,
            },
            {
                "source_type": "datasheet_spec_metadata",
                "path": "inputs/datasheet_spec_metadata.json",
                "format": "json",
                "required_for_release": True,
            },
            {
                "source_type": "revision_history",
                "path": "inputs/revision_history.csv",
                "format": "csv",
                "required_for_release": True,
            },
            {
                "source_type": "authority_map",
                "path": "authority/authority_map.json",
                "format": "json",
                "required_for_release": True,
            },
        ],
        "authority_map_ref": "authority/authority_map.json",
        "allowed_file_reference_roots": ["files"],
        "document_inventory": document_declarations(basis),
        "file_references": file_references(basis),
        "relationship_declarations": relationship_declarations(basis),
    }


def scenario_definitions() -> dict:
    return {
        "schema_version": "0.4.0",
        "package_id": "PKG-JE-GDA-001",
        "base_package": "../package",
        "status": "author_reviewed_pending_owner_acceptance",
        "isolation_rule": (
            "Each scenario starts from the clean package and applies only the "
            "listed replacement or removal."
        ),
        "scenarios": [
            {
                "scenario_id": "GDA-S00-CLEAN",
                "title": "Clean package",
                "mutations": [],
                "expected_package_state": "automatic_pass",
                "qualification": (
                    "Only after complete repeatable extraction and deterministic "
                    "relationship evaluation."
                ),
            },
            {
                "scenario_id": "GDA-S01-REVISION",
                "title": "Assembly revision mismatch",
                "mutations": [
                    {
                        "operation": "replace",
                        "target": "files/drawings/JE-GDA-1000.pdf",
                        "source": (
                            "changed_artifacts/GDA-S01-REVISION/"
                            "JE-GDA-1000.pdf"
                        ),
                        "changed_condition": (
                            "Assembly title block revision B replaces clean "
                            "revision C; all other visible content is unchanged."
                        ),
                    }
                ],
                "expected_package_state": "automatic_fail",
            },
            {
                "scenario_id": "GDA-S02-BOM-NO-BALLOON",
                "title": "BOM item without assembly balloon",
                "mutations": [
                    {
                        "operation": "replace",
                        "target": "files/drawings/JE-GDA-1000.pdf",
                        "source": (
                            "changed_artifacts/GDA-S02-BOM-NO-BALLOON/"
                            "JE-GDA-1000.pdf"
                        ),
                        "changed_condition": (
                            "Balloon 7 is omitted; BOM and parts-list row 7 remain."
                        ),
                    }
                ],
                "expected_package_state": "automatic_fail",
            },
            {
                "scenario_id": "GDA-S03-BALLOON-NO-BOM",
                "title": "Assembly balloon without BOM row",
                "mutations": [
                    {
                        "operation": "replace",
                        "target": "files/drawings/JE-GDA-1000.pdf",
                        "source": (
                            "changed_artifacts/GDA-S03-BALLOON-NO-BOM/"
                            "JE-GDA-1000.pdf"
                        ),
                        "changed_condition": (
                            "Balloon 15 is added; no BOM or parts-list row 15 exists."
                        ),
                    }
                ],
                "expected_package_state": "automatic_fail",
            },
            {
                "scenario_id": "GDA-S04-QUANTITY",
                "title": "Bearing quantity conflict",
                "mutations": [
                    {
                        "operation": "replace",
                        "target": "files/drawings/JE-GDA-1000.pdf",
                        "source": (
                            "changed_artifacts/GDA-S04-QUANTITY/"
                            "JE-GDA-1000.pdf"
                        ),
                        "changed_condition": (
                            "Drawing parts-list item 6 quantity is 1; BOM "
                            "authority remains 2."
                        ),
                    }
                ],
                "expected_package_state": "automatic_fail",
            },
            {
                "scenario_id": "GDA-S05-MATERIAL",
                "title": "Driven shaft material conflict",
                "mutations": [
                    {
                        "operation": "replace",
                        "target": "files/drawings/JE-GDA-1103.pdf",
                        "source": (
                            "changed_artifacts/GDA-S05-MATERIAL/"
                            "JE-GDA-1103.pdf"
                        ),
                        "changed_condition": (
                            "Shaft detail material says AISI 4140; BOM authority "
                            "remains AISI 1045."
                        ),
                    }
                ],
                "expected_package_state": "automatic_fail",
            },
            {
                "scenario_id": "GDA-S06-FASTENER",
                "title": "Fastener size conflict",
                "mutations": [
                    {
                        "operation": "replace",
                        "target": "files/drawings/JE-GDA-1000.pdf",
                        "source": (
                            "changed_artifacts/GDA-S06-FASTENER/"
                            "JE-GDA-1000.pdf"
                        ),
                        "changed_condition": (
                            "Assembly note calls item 11 M10 x 25; BOM authority "
                            "remains M8 x 25."
                        ),
                    }
                ],
                "expected_package_state": "automatic_fail",
            },
            {
                "scenario_id": "GDA-S07-MISSING-DETAIL",
                "title": "Required guard bracket detail absent",
                "mutations": [
                    {
                        "operation": "remove",
                        "target": "files/drawings/JE-GDA-1105.pdf",
                        "changed_condition": (
                            "Registered required detail JE-GDA-1105 is absent."
                        ),
                    }
                ],
                "expected_package_state": "automatic_fail",
            },
            {
                "scenario_id": "GDA-S08-DEGRADED-SCAN",
                "title": "Unreadable title-block evidence",
                "mutations": [
                    {
                        "operation": "replace",
                        "target": "files/drawings/JE-GDA-1000.pdf",
                        "source": (
                            "changed_artifacts/GDA-S08-DEGRADED-SCAN/"
                            "JE-GDA-1000.pdf"
                        ),
                        "changed_condition": (
                            "The vector sheet is replaced by a noisy, skewed "
                            "150 DPI raster with a deliberately degraded title block."
                        ),
                    }
                ],
                "expected_package_state_options": [
                    "extraction_or_tool_failure",
                    "evaluator_uncertainty",
                ],
                "state_freeze_gate": "D-129",
            },
        ],
    }


def generate_degraded_scan(pdftoppm: Path) -> None:
    import numpy as np
    from PIL import Image, ImageEnhance, ImageFilter, ImageOps
    from reportlab.lib.pagesizes import LEDGER, landscape
    from reportlab.pdfgen import canvas

    source_pdf = DRAWING_DIR / "JE-GDA-1000.pdf"
    output_dir = CHANGED_DIR / "GDA-S08-DEGRADED-SCAN"
    output_dir.mkdir(parents=True, exist_ok=True)
    temp_dir = REPO_ROOT / "tmp" / "pdfs" / "jensen_guarded_drive" / "degraded"
    temp_dir.mkdir(parents=True, exist_ok=True)
    prefix = temp_dir / "assembly-150dpi"
    subprocess.run(
        [
            str(pdftoppm),
            "-f",
            "1",
            "-singlefile",
            "-png",
            "-r",
            "150",
            str(source_pdf),
            str(prefix),
        ],
        check=True,
    )
    image = Image.open(prefix.with_suffix(".png")).convert("L")
    image = image.rotate(
        0.65,
        resample=Image.Resampling.BICUBIC,
        expand=False,
        fillcolor=255,
    )
    image = ImageEnhance.Contrast(image).enhance(0.82)
    image = image.filter(ImageFilter.GaussianBlur(0.55))
    array = np.asarray(image, dtype=np.float32)
    noise = np.random.default_rng(3303).normal(0.0, 7.5, array.shape)
    array = np.clip(array + noise, 0, 255).astype(np.uint8)
    image = Image.fromarray(array, mode="L")

    width, height = image.size
    title_box = (
        int(width * 0.61),
        int(height * 0.75),
        int(width * 0.985),
        int(height * 0.985),
    )
    title = image.crop(title_box)
    title = title.resize(
        (max(1, title.width // 5), max(1, title.height // 5)),
        Image.Resampling.BILINEAR,
    ).resize(title.size, Image.Resampling.BILINEAR)
    title = ImageEnhance.Contrast(title).enhance(0.45)
    title = title.filter(ImageFilter.GaussianBlur(2.0))
    image.paste(title, title_box)
    image = ImageOps.autocontrast(image, cutoff=1)

    preview_path = RENDER_DIR / "degraded_scan_preview.jpg"
    image.save(preview_path, "JPEG", quality=62, optimize=True)
    output_pdf = output_dir / "JE-GDA-1000.pdf"
    page_size = landscape(LEDGER)
    document = canvas.Canvas(str(output_pdf), pagesize=page_size, pageCompression=1)
    document.setTitle("JE-GDA-1000 degraded development scan")
    document.setAuthor("Jensen Engineering project - synthetic development artifact")
    document.drawImage(
        str(preview_path),
        0,
        0,
        width=page_size[0],
        height=page_size[1],
        preserveAspectRatio=False,
        mask="auto",
    )
    document.showPage()
    document.save()


def normalized_rect(x0, y0, x1, y1) -> list[list[float]]:
    return [
        [round(x0, 6), round(y0, 6)],
        [round(x1, 6), round(y0, 6)],
        [round(x1, 6), round(y1, 6)],
        [round(x0, 6), round(y1, 6)],
    ]


def balloon_regions() -> list[dict]:
    page_width = 431.8
    page_height = 279.4
    centers = {
        1: (22.0, 220.0),
        2: (22.0, 200.0),
        3: (22.0, 180.0),
        4: (22.0, 160.0),
        5: (22.0, 140.0),
        6: (22.0, 120.0),
        7: (22.0, 100.0),
        8: (272.0, 220.0),
        9: (272.0, 200.0),
        10: (272.0, 180.0),
        11: (272.0, 160.0),
        12: (272.0, 140.0),
        13: (272.0, 120.0),
        14: (272.0, 100.0),
        15: (272.0, 82.0),
    }
    radius = 5.5
    regions = []
    for item, (x, y_bottom) in centers.items():
        x0 = (x - radius) / page_width
        x1 = (x + radius) / page_width
        top = 1.0 - (y_bottom + radius) / page_height
        bottom = 1.0 - (y_bottom - radius) / page_height
        regions.append(
            {
                "region_id": f"assembly_balloon_{item}",
                "document_id": "DOC-DWG-GDA-1000",
                "page_number": 1,
                "polygon_normalized_top_left": normalized_rect(x0, top, x1, bottom),
                "expected_text": str(item),
                "clean_package_expected": item <= 14,
                "scenario_only": (
                    "GDA-S03-BALLOON-NO-BOM" if item == 15 else None
                ),
            }
        )
    return regions


def package_input_hashes() -> list[dict]:
    records = []
    for path in sorted(PACKAGE_DIR.rglob("*")):
        if path.is_file():
            records.append(
                {
                    "path": posix_relative(path, PACKAGE_DIR),
                    "sha256": sha256_file(path),
                    "bytes": path.stat().st_size,
                }
            )
    return records


def build_truth(basis: dict, scenarios: dict) -> dict:
    bom_locations = []
    for item in basis["bom"]:
        row = 5 + item["item"]
        bom_locations.append(
            {
                "item": item["item"],
                "item_id": item["item_id"],
                "part_number": item["part_number"],
                "quantity": item["quantity"],
                "material_or_specification": item["material_or_specification"],
                "workbook_locator": {
                    "source_file": "files/control/bom.xlsx",
                    "sheet_name": "BOM",
                    "row_range": f"A{row}:H{row}",
                    "quantity_cell": f"D{row}",
                    "material_cell": f"F{row}",
                },
                "csv_locator": {
                    "source_file": "inputs/bom_or_equipment_list.csv",
                    "row_number": item["item"] + 1,
                    "row_key": item["item_id"],
                },
            }
        )
    expected_relationships = []
    for item in basis["bom"]:
        expected_relationships.append(
            {
                "relationship_id": f"TRUTH-ITEM-BALLOON-{item['item']:03d}",
                "item_id": item["item_id"],
                "item_number": item["item"],
                "part_number": item["part_number"],
                "balloon_region_id": f"assembly_balloon_{item['item']}",
                "assembly_drawing": "JE-GDA-1000",
                "required": True,
            }
        )
    return {
        "schema_version": "0.4.0",
        "truth_id": "TRUTH-PKG-JE-GDA-001-V1",
        "package_id": basis["package_id"],
        "status": "author_reviewed_pending_owner_acceptance",
        "truth_class": "development_only_not_held_out",
        "candidate_access_rule": (
            "Candidate extraction and evaluation may read package/ only. "
            "truth/ and scenario expected outcomes are excluded."
        ),
        "input_hashes": package_input_hashes(),
        "clean_expected_package_state": "automatic_pass",
        "clean_state_qualification": (
            "Applies only after complete repeatable extraction, authority "
            "resolution, and deterministic evaluation. No run is authorized by P6.1."
        ),
        "document_expectations": [
            {
                "document_id": drawing["document_id"],
                "drawing_number": drawing["drawing_number"],
                "title": drawing["title"],
                "revision": drawing["revision"],
                "sheet": drawing["sheet"],
                "status": drawing["status"],
                "file_path": drawing["file_path"],
            }
            for drawing in basis["drawing_register"]
        ],
        "assembly_regions": [
            {
                "region_id": "assembly_title_block",
                "document_id": "DOC-DWG-GDA-1000",
                "page_number": 1,
                "polygon_normalized_top_left": normalized_rect(
                    0.61, 0.75, 0.985, 0.985
                ),
                "expected_fields": {
                    "drawing_number": "JE-GDA-1000",
                    "revision": "C",
                    "sheet": "1 OF 1",
                    "title": "GUARDED DRIVE ASSEMBLY",
                    "status": "DEMONSTRATOR RELEASE",
                },
            },
            {
                "region_id": "assembly_title_revision",
                "document_id": "DOC-DWG-GDA-1000",
                "page_number": 1,
                "polygon_normalized_top_left": normalized_rect(
                    0.958, 0.885, 0.985, 0.955
                ),
                "expected_text": "C",
            },
            {
                "region_id": "assembly_revision_table",
                "document_id": "DOC-DWG-GDA-1000",
                "page_number": 1,
                "polygon_normalized_top_left": normalized_rect(
                    0.70, 0.04, 0.88, 0.20
                ),
                "expected_revisions": ["A", "B", "C"],
            },
            {
                "region_id": "assembly_parts_list",
                "document_id": "DOC-DWG-GDA-1000",
                "page_number": 1,
                "polygon_normalized_top_left": normalized_rect(
                    0.70, 0.23, 0.89, 0.68
                ),
                "expected_item_numbers": list(range(1, 15)),
            },
            {
                "region_id": "assembly_exploded_view",
                "document_id": "DOC-DWG-GDA-1000",
                "page_number": 1,
                "polygon_normalized_top_left": normalized_rect(
                    0.10, 0.12, 0.57, 0.61
                ),
                "expected_representation": "all BOM items represented",
            },
            {
                "region_id": "assembly_top_view",
                "document_id": "DOC-DWG-GDA-1000",
                "page_number": 1,
                "polygon_normalized_top_left": normalized_rect(
                    0.11, 0.61, 0.46, 0.91
                ),
                "expected_representation": "assembled top view",
            },
            {
                "region_id": "assembly_detail_reference_1105",
                "document_id": "DOC-DWG-GDA-1000",
                "page_number": 1,
                "polygon_normalized_top_left": normalized_rect(
                    0.17, 0.91, 0.52, 0.945
                ),
                "expected_text": "JE-GDA-1101 THROUGH JE-GDA-1105",
            },
            {
                "region_id": "assembly_fastener_callout_item_11",
                "document_id": "DOC-DWG-GDA-1000",
                "page_number": 1,
                "polygon_normalized_top_left": normalized_rect(
                    0.17, 0.935, 0.56, 0.965
                ),
                "expected_text": "ITEM 11: 8X M8 x 25 HEX BOLT WITH ITEM 12 WASHER",
            },
        ]
        + balloon_regions(),
        "detail_regions": [
            {
                "region_id": "shaft_material_note",
                "document_id": "DOC-DWG-GDA-1103",
                "page_number": 1,
                "polygon_normalized_top_left": normalized_rect(
                    0.12, 0.80, 0.37, 0.91
                ),
                "expected_text": (
                    "MATERIAL: AISI 1045 - DECLARED DEMONSTRATOR VALUE ONLY"
                ),
            }
        ],
        "bom_expectations": bom_locations,
        "expected_relationships": expected_relationships,
        "scenario_expected_states": [
            {
                "scenario_id": scenario["scenario_id"],
                "expected_package_state": scenario.get("expected_package_state"),
                "expected_package_state_options": scenario.get(
                    "expected_package_state_options"
                ),
            }
            for scenario in scenarios["scenarios"]
        ],
        "authority_map_ref": "../package/authority/authority_map.json",
        "change_history": [
            {
                "truth_revision": "1",
                "date": basis["created_date"],
                "description": (
                    "Initial development truth authored from the accepted P6.0 "
                    "demonstrator specification and deterministic P6.1 source."
                ),
                "review_status": "author_reviewed_pending_owner_acceptance",
            }
        ],
    }


def expected_redlines() -> dict:
    entries = [
        (
            "GDA-S01-REVISION",
            "assembly_title_revision",
            "REVISION CONFLICT: DRAWING B / REGISTER C. VERIFY CURRENT RELEASE.",
            "hold_release_and_resolve_revision",
        ),
        (
            "GDA-S02-BOM-NO-BALLOON",
            "assembly_balloon_7",
            "BOM ITEM 7 HAS NO ACCEPTED ASSEMBLY BALLOON.",
            "hold_release_and_confirm_item_representation",
        ),
        (
            "GDA-S03-BALLOON-NO-BOM",
            "assembly_balloon_15",
            "BALLOON 15 DOES NOT RESOLVE TO A BOM ROW.",
            "hold_release_and_resolve_undocumented_item",
        ),
        (
            "GDA-S04-QUANTITY",
            "assembly_parts_list",
            "ITEM 6 QUANTITY CONFLICT: DRAWING 1 / BOM 2.",
            "hold_release_and_resolve_quantity",
        ),
        (
            "GDA-S05-MATERIAL",
            "shaft_material_note",
            "SHAFT MATERIAL CONFLICT: DETAIL 4140 / BOM 1045.",
            "hold_release_and_resolve_material",
        ),
        (
            "GDA-S06-FASTENER",
            "assembly_fastener_callout_item_11",
            "ITEM 11 SIZE CONFLICT: DRAWING M10 / BOM M8.",
            "hold_release_and_resolve_fastener",
        ),
        (
            "GDA-S07-MISSING-DETAIL",
            "assembly_detail_reference_1105",
            "REQUIRED DETAIL JE-GDA-1105 IS MISSING FROM THE PACKAGE.",
            "hold_release_and_restore_or_remove_reference",
        ),
        (
            "GDA-S08-DEGRADED-SCAN",
            "assembly_title_block",
            "TITLE-BLOCK EVIDENCE IS NOT RELIABLY READABLE. HUMAN REVIEW REQUIRED.",
            "abstain_and_request_readable_source",
        ),
    ]
    return {
        "schema_version": "0.4.0",
        "package_id": "PKG-JE-GDA-001",
        "status": "author_reviewed_pending_owner_acceptance",
        "source_drawing_policy": "never_modify_source_pdf",
        "review_lens": "package_assurance",
        "redlines": [
            {
                "redline_id": f"REDLINE-{scenario_id}",
                "scenario_id": scenario_id,
                "anchor_region_id": anchor,
                "markup_text": text,
                "authoring_method": "reviewed_expected_sidecar",
                "status": "candidate_expected_redline",
                "expected_reviewer_action": action,
                "human_authority_required": True,
            }
            for scenario_id, anchor, text, action in entries
        ],
    }


def build_rights_record(basis: dict) -> dict:
    return {
        "schema_version": "0.4.0",
        "package_id": basis["package_id"],
        "status": "author_reviewed_pending_owner_acceptance",
        "artifact_rights": {
            "design_basis": "self-authored",
            "cad_geometry": "self-authored deterministic scripted BREP",
            "drawing_content": "self-authored",
            "bom_and_control_data": "self-authored",
            "fault_scenarios": "self-authored",
            "freecad_templates": (
                "Used through the installed FreeCAD 1.1.1 runtime; template "
                "source is not copied into this repository."
            ),
        },
        "prohibited_content_checks": {
            "client_or_confidential_data": False,
            "proprietary_third_party_design": False,
            "restricted_standard_text": False,
            "external_vendor_drawing_or_datasheet": False,
            "image_generation_model": False,
            "ocr_or_multimodal_model": False,
        },
        "declared_reference_strings": [
            "ASTM A36",
            "AISI 1045",
        ],
        "reference_string_policy": (
            "Names are development values only. No controlled requirements, "
            "tables, limits, clauses, or standard text are copied or asserted."
        ),
        "intended_use": basis["intended_use"],
        "use_restriction": basis["disclaimer"],
    }


def write_hash_inventory() -> None:
    hash_path = PROVENANCE_DIR / "artifact_hashes.json"
    files = [
        path
        for path in CASE_ROOT.rglob("*")
        if path.is_file() and path.resolve() != hash_path.resolve()
    ]
    payload = {
        "schema_version": "0.4.0",
        "package_id": "PKG-JE-GDA-001",
        "algorithm": "sha256",
        "path_style": "case-relative POSIX",
        "self_exclusion": (
            "provenance/artifact_hashes.json is excluded to avoid recursive hashing."
        ),
        "artifacts": [
            {
                "path": posix_relative(path, CASE_ROOT),
                "bytes": path.stat().st_size,
                "sha256": sha256_file(path),
            }
            for path in sorted(files)
        ],
    }
    write_json(hash_path, payload)


def materialize_scenario(scenario_id: str, destination: Path) -> None:
    allowed_roots = [(REPO_ROOT / "runs").resolve(), (REPO_ROOT / "tmp").resolve()]
    resolved = destination.resolve()
    if not any(root in resolved.parents for root in allowed_roots):
        raise ValueError("Scenario destination must be a child of runs/ or tmp/.")
    destination = resolved
    definitions = load_json(SCENARIO_DIR / "scenario_definitions.json")
    scenario = next(
        (
            item
            for item in definitions["scenarios"]
            if item["scenario_id"] == scenario_id
        ),
        None,
    )
    if scenario is None:
        raise ValueError(f"Unknown scenario: {scenario_id}")
    if destination.exists():
        shutil.rmtree(destination)
    shutil.copytree(PACKAGE_DIR, destination)
    for mutation in scenario.get("mutations", []):
        target = destination / Path(mutation["target"])
        if mutation["operation"] == "remove":
            target.unlink()
        elif mutation["operation"] == "replace":
            source = SCENARIO_DIR / Path(mutation["source"])
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
        else:
            raise ValueError(f"Unsupported mutation operation: {mutation['operation']}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--pdftoppm",
        type=Path,
        help="Exact pdftoppm executable used to create the degraded scan.",
    )
    parser.add_argument(
        "--materialize",
        help="Optional scenario ID to materialize after finalization.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Destination under runs/ or tmp/ for --materialize.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    require_artifacts()
    basis = load_json(DESIGN_BASIS_PATH)
    build_control_files(basis)
    authority = build_authority_map(basis)
    write_json(AUTHORITY_DIR / "authority_map.json", authority)
    write_json(PACKAGE_DIR / "package_manifest.json", build_manifest(basis))
    scenarios = scenario_definitions()
    write_json(SCENARIO_DIR / "scenario_definitions.json", scenarios)
    write_json(PROVENANCE_DIR / "rights_and_tooling.json", build_rights_record(basis))
    if args.pdftoppm:
        if not args.pdftoppm.is_file():
            raise FileNotFoundError(args.pdftoppm)
        generate_degraded_scan(args.pdftoppm)
    degraded_pdf = (
        CHANGED_DIR
        / "GDA-S08-DEGRADED-SCAN"
        / "JE-GDA-1000.pdf"
    )
    if not degraded_pdf.is_file():
        raise FileNotFoundError(
            "Degraded scan is missing. Run with --pdftoppm before finalization."
        )
    write_json(TRUTH_DIR / "development_truth.json", build_truth(basis, scenarios))
    write_json(TRUTH_DIR / "expected_redlines.json", expected_redlines())
    write_hash_inventory()
    if args.materialize:
        if not args.output:
            raise ValueError("--output is required with --materialize")
        materialize_scenario(args.materialize, args.output)


if __name__ == "__main__":
    main()
