# Cisco CUCM Call Records Add-on for Splunk

**Download:** [TA-cisco_cucm_calls_for_splunk-1.0.0.tgz](https://github.com/zmour/TA-cisco_cucm_calls_for_splunk/releases/latest)

Calls of Cisco Unified Communications Manager: call records (CDR), call quality (CMR) and the list of the phones from AXL.

- Version: 1.0.0
- Author: Ali Zemour (ali.zemour@gmail.com)
- Works with: Splunk Cloud Platform, Splunk Enterprise 9.x and 10.x, Splunk Enterprise Security
- CIM data models: none (reference data)

## Data collected

| Input | Source type | CIM |
|---|---|---|
| Phones (AXL) | `cisco:cucm:phone` | - |
| Same bucket input, forwarder or syslog | `cisco:cucm:cdr` | - |
| Same bucket input, forwarder or syslog | `cisco:cucm:cmr` | - |

## Install

1. Install the add-on on the search heads. On Splunk Enterprise with a distributed setup, install it on the heavy forwarder that runs the inputs and on the indexers too.
2. Splunk Cloud: install it from the app browser, inputs run on the search head (Victoria Experience) or on the IDM (Classic Experience).

## Get access to the source

1. In CUCM, service parameters: CDR Enabled Flag = True, and Call Diagnostics Enabled = Enabled Only When CDR Enabled Flag is True.
2. Unified Serviceability > Tools > CDR Management: add a billing application server with SFTP, on a host that has a Splunk forwarder.
3. On this forwarder, install the add-on and read the files:

       [batch:///data/cucm/cdr_*]
       move_policy = sinkhole
       sourcetype = cisco:cucm:cdr

       [batch:///data/cucm/cmr_*]
       move_policy = sinkhole
       sourcetype = cisco:cucm:cmr

4. The second line of each file gives the types of the columns. It becomes one event without a number in cdrRecordType: the app leaves it out.
5. AXL is optional: it gives the site and the owner of each phone. Set the interval to one day (86400).

## Configure

1. Open the add-on, then **Configuration > Account > Add**. Secrets are encrypted by Splunk.
2. If your Splunk server goes through a proxy, fill in **Configuration > Proxy**. Every call of the add-on uses it.
3. Open **Inputs > Create New Input**, choose the account, the index and the interval.

## Check

```
sourcetype IN ("cisco:cucm:cdr", "cisco:cucm:cmr", "cisco:cucm:phone") | stats count by sourcetype, event_class
```

Logs of the add-on: `index=_internal source=*ta-cisco_cucm_calls_for_splunk*`. Set the level to DEBUG in **Configuration > Logging** for details.

## How the collection works

- The position is kept in the KV store: a restart neither loses nor repeats events.
- HTTP 429 and 5xx answers are retried up to 5 times, with the delay asked by the service (Retry-After).
- If a poll fails half-way, the next one fills the gap. Delivery is at least once.
- Only https is allowed, and redirects are refused so that a credential never reaches another host.

## Third-party software

requests, urllib3, certifi, idna, charset-normalizer, PySocks, solnlib, splunktaucclib, splunk-sdk, defusedxml, sortedcontainers. Their licenses are in the `lib` folder.

Cisco is a trademark of its owner. This add-on is not affiliated with or endorsed by Cisco.

## License

Apache-2.0. Bundled libraries keep their own license.

## Release notes 1.0.1

- Fixed: the bundled Python libraries now work with both Python 3.9 and Python 3.13. Version 1.0.0 failed to start on Python 3.9.

## Screenshots

The values are samples.

![Inputs](.github/screenshots/1_inputs.png)

![New input](.github/screenshots/2_new_input.png)

![Account](.github/screenshots/3_account.png)

![New account](.github/screenshots/4_new_account.png)

![Proxy](.github/screenshots/5_proxy.png)
