"""Christian Köhler – manifest product identity, independent API version.

No HA import. Matching hard-coded copies cannot replace the manifest expression.
Loader generation is independent of the product patch (333 survives 1.0.3).
"""
import ast
import json
from pathlib import Path
import re

COMPONENT = Path(__file__).resolve().parents[1] / "custom_components/weather_router"
MANIFEST_EXPRESSION = '''str(json.loads(
    (Path(__file__).with_name("manifest.json")).read_text(encoding="utf-8")
)["version"])'''
VERSION = r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"


def _value(content, pattern, surface):
    hits = re.findall(pattern, content, flags=re.MULTILINE)
    if len(hits) != 1:
        raise AssertionError(f"{surface}: genau eine Versionsangabe erwartet, gefunden {len(hits)}")
    return hits[0]


def _assignment(tree, name):
    hits = []
    for node in ast.walk(tree):
        targets = node.targets if isinstance(node, ast.Assign) else (
            [node.target] if isinstance(node, ast.AnnAssign) else [])
        if any(isinstance(target, ast.Name) and target.id == name for target in targets):
            hits.append(node.value)
    if len(hits) != 1 or hits[0] is None:
        raise AssertionError(f"Backend {name}: genau eine Zuweisung erwartet")
    return hits[0]


def assert_current_version_surfaces(case, backend, lab, loader, manifest=None):
    if manifest is None:
        manifest = json.loads((COMPONENT / "manifest.json").read_text(encoding="utf-8"))
    case.assertEqual(manifest["domain"], "weather_router")
    case.assertEqual(manifest["name"], "WeatherRouter")
    version = manifest["version"]
    case.assertIsInstance(version, str)
    case.assertRegex(version, "^" + VERSION + r"(?:\.dev[1-9]\d*)?$" )
    build = tuple(map(int, version.split(".dev", 1)[0].split(".")))
    case.assertGreaterEqual(build, (1, 0, 3), "Kein Rückfall hinter die geschützte 1.0.3-Basis")
    if ".dev" in version:
        case.assertGreater(build, (1, 0, 3), "DEV muss oberhalb der geschützten FINAL-Basis liegen")
    tree = ast.parse(backend)
    case.assertEqual(ast.dump(_assignment(tree, "DEV_BUILD_VERSION")),
                     ast.dump(ast.parse(MANIFEST_EXPRESSION, mode="eval").body),
                     "Backend muss seine Produktversion aus manifest.json lesen")
    case.assertEqual(ast.dump(_assignment(tree, "INTEGRATION_VERSION")),
                     ast.dump(ast.Name(id="DEV_BUILD_VERSION", ctx=ast.Load())))
    backend_loader = ast.literal_eval(_assignment(tree, "DEV_LOADER_REV"))
    for name, expected in (("API_CONTRACT_VERSION", 1), ("CONSUMER_CONTRACT_VERSION", 1),
                           ("CONSUMER_CONTRACT_NAME", "weather_router.consumer")):
        case.assertEqual(ast.literal_eval(_assignment(tree, name)), expected, name)
    lab_build = _value(lab, r'^\s*(?:const\s+)?WR_LAB_BUILD_VERSION\s*=\s*"([^"\n]+)"', "Labor-Build")
    loader_build = _value(loader, r'^\s*(?:const\s+)?WR_LAB_BUILD_VERSION\s*=\s*"([^"\n]+)"', "Frontend-Loader-Build")
    frontend_loader = _value(loader, r'^\s*(?:const\s+)?LOADER_REV\s*=\s*"([^"\n]+)"', "Frontend-Loader")
    case.assertEqual(version, lab_build, "Manifest und Labor nicht synchron")
    case.assertEqual(version, loader_build, "Manifest und Frontend-Loader nicht synchron")
    case.assertEqual(backend_loader, frontend_loader, "Loader-Kennungen nicht synchron")
    match = re.fullmatch(r"(0|[1-9]\d*)\.(0|[1-9]\d*)-loader-([1-9]\d*)", backend_loader)
    case.assertIsNotNone(match, "Ungültige Loader-Kennung")
    case.assertEqual(tuple(map(int, match.groups()[:2])), build[:2], "Falsche Loader-Produktlinie")
    generation = int(match.group(3))
    case.assertGreaterEqual(generation, 333, "Geschützte Loadergeneration darf nicht sinken")
    return build, generation
