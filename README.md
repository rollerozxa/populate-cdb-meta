# populate-cdb-meta
Populates a `.cdb.json` meta file based on existing metadata for a package that already exists on ContentDB, using the ContentDB API.

Slightly experimental. Requires the `requests` Python library, but you likely already have that installed.

## Usage

```bash
python populate-cdb-meta.py <username> <package>
```
