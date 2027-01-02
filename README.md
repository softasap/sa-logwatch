sa-logwatch
===========

Implementation of the logwatch - handy script that would mail you overview for your system

[![Build Status](https://github.com/softasap/sa-logwatch/workflows/CI/badge.svg?event=push)](https://github.com/softasap/sa-logwatch/actions?query=workflow%3ACI)


Logwatch is a log parsing program that analyzes and generates daily reports on your system’s log activity. Logwatch does not provide real time alerts, but instead will create a digest organized by systems for ease of review. More advanced users can also pair Logwatch with custom analysis scripts to fine-tune their reports

Supported platforms: Ubuntu (jammy, noble), Debian (bookworm, trixie),
Rocky Linux 9 (logwatch from EPEL 9). **Alpine is NOT supported** (logwatch
is a perl-based analyzer, not packaged for Alpine).

Important: by default package would try to install local mail server, thus we would recommend to install & configure it on your own,
for example, via sa-postfix role.


Example of use: check box-example

Simple:

```YAML

     - {
         role: "sa-postfix"
       } 
     - {
         role: "sa-logwatch"
       }

```


Advanced:

```YAML

logwatch_mail_to: "root@localhost"  # Email Address which Logwatch reports to                                                                                                                               
logwatch_detail: "low"            # The level of detail in the Logwatch report
logwatch_range: "yesterday"       # The default time range for the Logwatch report
logwatch_output: "stdout"         # The output method of the Logwatch report
logwatch_format: "text"           # The format of the Logwatch report

logwatch_conf_custom_props:
   - {regexp: '^[#]?Output =.*', line: 'Output = {{logwatch_output}}'}
   - {regexp: '^[#]?Format =.*', line: 'Format = {{logwatch_format}}'}                                                                                                                                      
   - {regexp: '^[#]?Range =.*', line: 'Range = {{logwatch_range}}'}
   - {regexp: '^[#]?Detail =.*', line: 'Detail = {{logwatch_range}}'}
   - {regexp: '^[#]?MailTo =.*', line: 'MailTo = {{logwatch_mail_to}}'}


```

```YAML

     - {
         role: "sa-postfix"
       }


     - {
         role: "sa-logwatch",
         logwatch_mail_to: "root@localhost",  # Email Address which Logwatch reports to
         logwatch_detail: "low",            # The level of detail in the Logwatch report
         logwatch_range: "yesterday",       # The default time range for the Logwatch report
         logwatch_output: "stdout",         # The output method of the Logwatch report
         logwatch_format: "text"           # The format of the Logwatch report
       }

```

```YAML

     - {
         role: "sa-postfix"
       }


     - {
         role: "sa-logwatch",
         logwatch_conf_props: "{{logwatch_conf_custom_props}}"
       }


```


Role variables (defaults, see `defaults/main.yml`):

| Variable | Default | Purpose |
|----------|---------|---------|
| `option_setup_cron` | `false` | register a role-owned cron entry for logwatch (`logwatch_cron_time` schedule, `--output mail`) |
| `logwatch_cron_time` | `daily` | cron special_time for the role entry |
| `logwatch_mail_to` | `root@localhost` | Email Address which Logwatch reports to |
| `logwatch_detail` | `low` | The level of detail in the Logwatch report |
| `logwatch_range` | `yesterday` | The default time range for the Logwatch report |
| `logwatch_output` | `stdout` | The output method of the Logwatch report |
| `logwatch_format` | `text` | The format of the Logwatch report |
| `logwatch_conf_default_props` | (see defaults) | lineinfile patches applied to `/usr/share/logwatch/default.conf/logwatch.conf` (Output/Format/Range/Detail/MailTo) |
| `logwatch_conf_props` | `[]` | your additional lineinfile patches, same format |

The package-shipped cron file (`/etc/cron.daily/00logwatch` on Debian/Ubuntu,
`/etc/cron.daily/0logwatch` on EL) is removed — when `option_setup_cron` is
enabled the role registers its own entry instead, so the schedule stays
role-owned.


To view logwatch output use less :
```bash
sudo logwatch | less
```

To email a logwatch report for the past 7 days to an email address, enter the following and replace mail@domain.com with the required email:

```bash
sudo logwatch --mailto mail@domain.com --output mail --format html --range 'between -7 days and today' 
```


Molecule testing
----------------

Default scenario (libvirt/KVM, local): `make molecule-libvirt`
(= `MOLECULE_TEST_ROLE=sa-logwatch poetry run molecule test -s default`)
across ubuntu2404, debian13 and rocky9 (logwatch from EPEL 9). Acceptance
proves the analyzer WORKS: config patches applied, the package cron file
replaced by the role cron entry, and a REAL report run (`/usr/sbin/logwatch
--range today`) exiting 0 with a non-empty report carrying the Logwatch
header. Docker scenario (CI): `make molecule-docker` — geerlingguy
ubuntu2404/ubuntu2604 containers with the safe cgroup-v2 recipe; logwatch
runs pure userspace, so the same gold report-run acceptance executes
in-container.


Copyright and license
---------------------


Code licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) or the [MIT License] (http://opensource.org/licenses/MIT).

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)
