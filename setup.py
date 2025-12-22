from setuptools import setup, find_packages

with open("requirements.txt") as f:
	install_requires = f.read().strip().split("\n")

from frappe_push_notifications import __version__ as version

setup(
	name="frappe_push_notifications",
	version=version,
	description="Backend-only Firebase Push Notifications for Frappe",
	author="Antigravity",
	author_email="bot@example.com",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
