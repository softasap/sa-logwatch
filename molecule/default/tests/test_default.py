import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ["MOLECULE_INVENTORY_FILE"]).get_hosts("all")


def test_hosts_file(host):
    f = host.file("/etc/hosts")

    assert f.exists
    assert f.user == "root"
    assert f.group == "root"


def test_logwatch_installed(host):
    assert host.package("logwatch").is_installed
    assert host.file("/usr/sbin/logwatch").exists


def test_logwatch_config(host):
    assert host.file("/usr/share/logwatch/default.conf/logwatch.conf").exists
