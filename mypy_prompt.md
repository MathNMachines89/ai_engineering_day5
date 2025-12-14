Here’s a ready-to-paste **Cursor Agent prompt** you can use. It tells Cursor to analyze your repo and produce a robust `pyproject.toml` with production-grade **mypy** settings, plus sensible overrides and comments.

---

**Prompt for Cursor Agent:**

You are an experienced AI engineer configuring **mypy** for a production-grade Python monorepo. Inspect this repository and generate/modify `pyproject.toml` to include a high-quality `[tool.mypy]` configuration tailored to the codebase.

### Context about this repo

* Source layout: default to `src/` package layout if present; otherwise infer.
* Test layout: default to `tests/` (pytest-style).
* Python version: infer from `.python-version`, `runtime.txt`, `Dockerfile`, `pyproject.toml` `requires-python`, or the highest version used in CI. If ambiguous, use **3.11**.
* Typing ecosystem: detect Pydantic (v1 or v2), SQLAlchemy, attrs, dataclasses, FastAPI, Django, or anything else requiring mypy plugins.
* Third-party libraries lacking stubs: detect and group for targeted `ignore_missing_imports`.

### Goals

1. Enable **strict** and actionable type checking for app/src code, with slightly relaxed rules for tests and generated code.
2. Make the config **fast** (incremental, cache) and **developer-friendly** (clear comments, minimal false positives).
3. Keep it **granular**: global strict defaults + per-module overrides where appropriate.
4. Ensure compatibility with namespace packages and `src/`-layout imports.

### Deliverables

* Produce a **single** updated `pyproject.toml` section for mypy (ready to paste) inside a fenced TOML code block.
* Include **helpful comments** explaining each non-obvious option (use `#` comments).
* Provide **module overrides** for tests, migrations, and any codegen directories you detect.
* Add plugin setup only if actually used in this repo; otherwise omit.
* Add a short **“How to run”** snippet as comments at the end.

### Requirements & Options

Configure `[tool.mypy]` with these defaults unless the repo demands otherwise:

* Core

  * `python_version = "<DETECTED_OR_3.11>"`
  * `strict = true`  # prefer strict; if too noisy, emulate strict via explicit flags
  * `warn_unused_configs = true`
  * `warn_redundant_casts = true`
  * `warn_unused_ignores = true`
  * `warn_return_any = true`
  * `no_implicit_optional = true`
  * `disallow_any_generics = true`
  * `disallow_incomplete_defs = true`
  * `disallow_untyped_defs = true`
  * `check_untyped_defs = true`
  * `no_implicit_reexport = true`
  * `explicit_package_bases = true`  # if src layout or namespace pkgs detected
  * `namespace_packages = true`      # if namespace pkgs detected
  * `mypy_path = ["src"]`            # include only if src layout present

* Performance & UX

  * `incremental = true`
  * `cache_dir = ".mypy_cache"`
  * `plugins = [...]`  # include only the ones actually used:

    * Pydantic v2: `"pydantic.mypy"`
    * SQLAlchemy: `"sqlalchemy.ext.mypy.plugin"`
    * attrs: `"attrs"`

* Scope

  * `files = ["src", "tests"]`  # adjust if different layout detected
  * `exclude = [".venv/", "venv/", "build/", "dist/", "docs/_build/", "node_modules/", "scripts/.*\\.pyi?$"]`

* Stubs / missing imports

  * Add an **overrides** block for known third-party packages missing types (populate from actual imports), e.g.:

    * `["PACKAGE_WITHOUT_STUBS.*"]` → `ignore_missing_imports = true`
  * If you detect `types-` stub packages in deps, do **not** ignore them.

* Per-module relaxations (use `[[tool.mypy.overrides]]`)

  * `tests.*` and `conftest`:

    * `disallow_untyped_defs = false`
    * `disallow_untyped_calls = false`
    * `warn_return_any = false`
  * Migrations or codegen (e.g., `alembic.*`, `migrations.*`, generated clients):

    * `ignore_errors = true` **or** loosen the strict flags above (choose the minimal relaxation).
  * Entry points (CLI) with dynamic imports: prefer targeted relaxations, not global.

* Pydantic specifics (only if detected)

  * Add `plugins = ["pydantic.mypy"]`
  * For Pydantic v1 vs v2, detect version and comment accordingly.
  * Prefer `from __future__ import annotations` if code supports it (note in comments).

* Django/FastAPI specifics (only if detected)

  * For Django: add `django` plugin only if actually used; otherwise omit.
  * For FastAPI with Pydantic: rely on Pydantic plugin + strict defaults.

* CI integration

  * Add comment showing a typical CI command:

    * `mypy --config-file pyproject.toml`
  * If repo has `pre-commit`, suggest (in comments) a hook config snippet.

### Output format

* Return **only** a single TOML code block containing the `[tool.mypy]` and any `[[tool.mypy.overrides]]` entries.
* Do **not** include prose outside the code block.
* Ensure the TOML is valid and merge-safe with an existing `pyproject.toml` (i.e., only add/update the mypy tool section).

### Example structure (YOU must fill specifics based on this repo)

* `[tool.mypy]` with strict defaults and detected `python_version`
* `files`, `exclude`, `mypy_path` (if `src/`)
* `plugins` (only if used)
* `[[tool.mypy.overrides]]` for:

  * tests,
  * migrations/codegen,
  * third-party libs w/o stubs.

At the end of the TOML, include commented **“How to run”** and **“Troubleshooting”** tips (short, 4–6 lines total).

---
