from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
from typing import Any

import pytest

from mech_eval_harness.package_assurance import validate_package_contract
from scripts.finalize_jensen_guarded_drive_package import materialize_scenario


ROOT = Path(__file__).resolve().parents[1]
CASE_ROOT = (
    ROOT
    / "benchmarks"
    / "package_assurance"
    / "development"
    / "jensen_guarded_drive_v1"
)
PACKAGE_ROOT = CASE_ROOT / "package"
EXPECTED_DRAWING_REVISIONS = {
    "JE-GDA-1000": "C",
    "JE-GDA-1101": "B",
    "JE-GDA-1102": "A",
    "JE-GDA-1103": "B",
    "JE-GDA-1104": "A",
    "JE-GDA-1105": "A",
}
EXPECTED_QUANTITIES = (1, 1, 1, 1, 1, 2, 1, 1, 2, 1, 8, 8, 4, 2)
EXPECTED_SCENARIOS = {
    "GDA-S00-CLEAN",
    "GDA-S01-REVISION",
    "GDA-S02-BOM-NO-BALLOON",
    "GDA-S03-BALLOON-NO-BOM",
    "GDA-S04-QUANTITY",
    "GDA-S05-MATERIAL",
    "GDA-S06-FASTENER",
    "GDA-S07-MISSING-DETAIL",
    "GDA-S08-DEGRADED-SCAN",
}


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def test_jensen_guarded_drive_public_contract_is_complete() -> None:
    validation = validate_package_contract(
        repository_root=ROOT,
        package_root=PACKAGE_ROOT,
    )

    assert validation.public_contract_complete is True
    assert validation.failed_gate_ids == ()
    assert all(gate.status == "passed" for gate in validation.gates)


def test_jensen_guarded_drive_register_and_bom_are_exact() -> None:
    register = _read_csv(PACKAGE_ROOT / "inputs" / "drawing_register.csv")
    bom = _read_csv(PACKAGE_ROOT / "inputs" / "bom_or_equipment_list.csv")

    assert {
        row["drawing_number"]: row["revision_id"] for row in register
    } == EXPECTED_DRAWING_REVISIONS
    assert all(row["required_for_release"] == "true" for row in register)

    assert [int(row["item_number"]) for row in bom] == list(range(1, 15))
    assert tuple(int(row["quantity"]) for row in bom) == EXPECTED_QUANTITIES
    assert len({row["item_id"] for row in bom}) == 14
    assert len({row["equipment_tag"] for row in bom}) == 14
    assert all(row["required_for_release"] == "true" for row in bom)

    workbook = PACKAGE_ROOT / "files" / "control" / "bom.xlsx"
    assert workbook.is_file()
    assert workbook.stat().st_size > 1000


def test_jensen_guarded_drive_manifest_files_and_cad_sources_exist() -> None:
    manifest = _load_json(PACKAGE_ROOT / "package_manifest.json")

    assert manifest["package_id"] == "PKG-JE-GDA-001"
    assert manifest["synthetic"] is True
    assert len(manifest["document_inventory"]) == 9
    assert len(manifest["file_references"]) == 9

    package_root = PACKAGE_ROOT.resolve()
    for reference in manifest["file_references"]:
        artifact = (PACKAGE_ROOT / reference["path"]).resolve()
        assert artifact.is_relative_to(package_root)
        assert artifact.is_file()
        assert artifact.stat().st_size > 100
        if artifact.suffix.lower() == ".pdf":
            assert artifact.read_bytes().startswith(b"%PDF-")

    for source_name in ("jensen_guarded_drive.FCStd", "jensen_guarded_drive.step"):
        source = CASE_ROOT / "source" / source_name
        assert source.is_file()
        assert source.stat().st_size > 10_000


def test_jensen_guarded_drive_scenarios_are_isolated_and_complete() -> None:
    definition = _load_json(CASE_ROOT / "scenarios" / "scenario_definitions.json")
    scenarios = definition["scenarios"]

    assert {scenario["scenario_id"] for scenario in scenarios} == EXPECTED_SCENARIOS
    assert definition["isolation_rule"].startswith(
        "Each scenario starts from the clean package"
    )

    clean = next(
        scenario
        for scenario in scenarios
        if scenario["scenario_id"] == "GDA-S00-CLEAN"
    )
    assert clean["mutations"] == []
    assert clean["expected_package_state"] == "automatic_pass"

    for scenario in scenarios:
        if scenario["scenario_id"] == "GDA-S00-CLEAN":
            continue
        assert len(scenario["mutations"]) == 1
        mutation = scenario["mutations"][0]
        assert mutation["operation"] in {"replace", "remove"}
        if mutation["operation"] == "replace":
            source = CASE_ROOT / "scenarios" / mutation["source"]
            assert source.is_file()
            assert source.stat().st_size > 100
        else:
            assert scenario["scenario_id"] == "GDA-S07-MISSING-DETAIL"
            assert "source" not in mutation


def test_jensen_guarded_drive_truth_and_redlines_cover_every_fault() -> None:
    truth = _load_json(CASE_ROOT / "truth" / "development_truth.json")
    redlines = _load_json(CASE_ROOT / "truth" / "expected_redlines.json")

    clean_balloon_items = {
        int(region["expected_text"])
        for region in truth["assembly_regions"]
        if region["region_id"].startswith("assembly_balloon_")
        and region["clean_package_expected"]
    }
    assert clean_balloon_items == set(range(1, 15))
    assert len(truth["bom_expectations"]) == 14
    assert len(truth["expected_relationships"]) == 14
    assert tuple(
        item["quantity"] for item in truth["bom_expectations"]
    ) == EXPECTED_QUANTITIES

    assert redlines["review_lens"] == "package_assurance"
    assert redlines["source_drawing_policy"] == "never_modify_source_pdf"
    assert {
        redline["scenario_id"] for redline in redlines["redlines"]
    } == EXPECTED_SCENARIOS - {"GDA-S00-CLEAN"}


def test_jensen_guarded_drive_rights_and_hash_evidence_are_current() -> None:
    rights = _load_json(CASE_ROOT / "provenance" / "rights_and_tooling.json")
    hashes = _load_json(CASE_ROOT / "provenance" / "artifact_hashes.json")
    truth = _load_json(CASE_ROOT / "truth" / "development_truth.json")

    assert rights["artifact_rights"]["design_basis"] == "self-authored"
    assert all(
        present is False
        for present in rights["prohibited_content_checks"].values()
    )

    for record in hashes["artifacts"]:
        artifact = CASE_ROOT / record["path"]
        assert artifact.is_file()
        assert artifact.stat().st_size == record["bytes"]
        assert _sha256(artifact) == record["sha256"]

    for record in truth["input_hashes"]:
        artifact = PACKAGE_ROOT / record["path"]
        assert artifact.is_file()
        assert artifact.stat().st_size == record["bytes"]
        assert _sha256(artifact) == record["sha256"]


@pytest.mark.parametrize("protected_root", [ROOT / "runs", ROOT / "tmp"])
def test_scenario_materialization_rejects_output_root(
    protected_root: Path,
) -> None:
    with pytest.raises(
        ValueError,
        match="must be a child of runs/ or tmp/",
    ):
        materialize_scenario("GDA-S00-CLEAN", protected_root)
