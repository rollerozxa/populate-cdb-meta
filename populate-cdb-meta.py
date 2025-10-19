#!/usr/bin/env python3
import requests
import json
import sys

CDB_DOMAIN = "https://content.luanti.org"

def get_donate_url(username, package, package_donate_url):
	# Special case field since it inherits from the user's donate URL. If it is the
	# same between /api/packages/ and /api/users/ then don't set it in .cdb.json.
	user = requests.get(f"{CDB_DOMAIN}/api/users/{username}/").json()

	if package_donate_url == user.get("donate_url"):
		return None
	else:
		return package_donate_url


def main(username, package):

	output_path = ".cdb.json"  # Output file path

	package = requests.get(f"{CDB_DOMAIN}/api/packages/{username}/{package}").json()

	# https://content.luanti.org/help/package_config/#cdbjson
	cdb_json = {
		"type": package.get("type").upper(),
		"title": package.get("title"),
		"name": package.get("name"),
		"short_description": package.get("short_description"),
		"dev_state": package.get("dev_state"),
		"tags": package.get("tags"),
		"content_warnings": package.get("content_warnings"),
		"license": package.get("license"),
		"media_license": package.get("media_license"),
		"long_description": package.get("long_description"),
		"repo": package.get("repo"),
		"website": package.get("website"),
		"issue_tracker": package.get("issue_tracker"),
		"forums": package.get("forums"),
		"video_url": package.get("video_url"),
		"donate_url": get_donate_url(username, package, package.get("donate_url")),
		"translation_url": package.get("translation_url"),
	}

	with open(output_path, "w", encoding="utf-8") as file:
		json.dump(cdb_json, file, indent=4, ensure_ascii=False)

if __name__ == "__main__":
	if len(sys.argv) != 3:
		print(f"Usage: {sys.argv[0]} <username> <package>")
		sys.exit(1)

	main(sys.argv[1], sys.argv[2])
