"""Apply FynqAi branding to files inherited from the Frappe base image.

The Frappe image is a runtime dependency, so its Python package and asset paths
must remain intact.  The visible brand strings and images, however, belong to
the product built on top of it.
"""

from pathlib import Path
import shutil


BENCH = Path("/home/frappe/frappe-bench")
FRAPPE = BENCH / "apps/frappe/frappe"
ERPNEXT = BENCH / "apps/erpnext"
IMAGES = ERPNEXT / "erpnext/public/images"


def replace_text(path: Path, old: str, new: str) -> None:
	text = path.read_text()
	if old not in text:
		raise RuntimeError(f"Expected branding text not found in {path}: {old!r}")
	path.write_text(text.replace(old, new))


def replace_image(source: str, target: str) -> None:
	source_path = IMAGES / source
	target_path = FRAPPE / "public/images" / target
	if not source_path.is_file():
		raise RuntimeError(f"Missing FynqERP image: {source_path}")
	if not target_path.is_file():
		raise RuntimeError(f"Missing Frappe image to replace: {target_path}")
	shutil.copyfile(source_path, target_path)


for source, target in (
	("fynqerp-logo.svg", "frappe-framework-logo.svg"),
	("fynqerp-favicon.svg", "frappe-favicon.svg"),
	("fynqerp-logo-full.svg", "frappe-comp-logo.svg"),
	("fynqerp-logo.png", "frappe-logo.png"),
	("fynqerp-logo.png", "frappe-framework-logo.png"),
	("fynqerp-logo.png", "frappe-wordmark.png"),
):
	replace_image(source, target)

hooks = FRAPPE / "hooks.py"
replace_text(hooks, 'app_title = "Frappe Framework"', 'app_title = "FynqAi"')
replace_text(
	hooks,
	'app_logo_url = "/assets/frappe/images/frappe-framework-logo.svg"',
	'app_logo_url = "/assets/erpnext/images/fynqerp-logo.svg"',
)
with hooks.open("a") as hooks_file:
	hooks_file.write("\n# Product branding: Frappe is a runtime, not a visible app.\nadd_to_apps_screen = []\n")

about_replacements = (
	("Open Source applications for the web.", "Business operations, simplified."),
	("Frappe Framework Version", "FynqAi Platform Version"),
	("&copy; Frappe Technologies Pvt. Ltd. and contributors", "&copy; FynqAi. All rights reserved."),
	('alt="Frappe"', 'alt="FynqAi"'),
	("`frappe: ", "`FynqAi: "),
	(
		'<div class="about-social-btns',
		'<div style="display: none" class="about-social-btns',
	),
	(
		'<div class="about-app-version',
		'<div style="display: none" class="about-app-version',
	),
)

source_about_replacements = (
	("const title = `${app_name}: ${app.version}`;", "const title = `${app.title}: ${app.version}`;"),
	("${app_name}: ${version_text}", "${__(app.title)}: ${version_text}"),
)

about_files = [FRAPPE / "public/js/frappe/ui/toolbar/about.js"]
about_files.extend(FRAPPE.glob("public/dist/js/desk.bundle.*.js"))

patched_bundle = False
for path in about_files:
	if not path.is_file():
		raise RuntimeError(f"Missing About dialog asset: {path}")
	text = path.read_text()
	if "Frappe Framework Version" not in text:
		continue
	replacements = about_replacements
	if not "dist/" in path.as_posix():
		replacements += source_about_replacements
	for old, new in replacements:
		if old not in text:
			raise RuntimeError(f"Expected About dialog text not found in {path}: {old!r}")
		text = text.replace(old, new)
	path.write_text(text)
	if "dist/" in path.as_posix():
		patched_bundle = True

if not patched_bundle:
	raise RuntimeError("No built desk bundle containing the About dialog was found")
