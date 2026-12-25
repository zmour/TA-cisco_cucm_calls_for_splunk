"""API description of this add-on, read by ta_core."""
ADDON = "TA-cisco_cucm_calls_for_splunk"
ROOT = "ta_cisco_cucm_calls_for_splunk"
STREAMS = {'cisco_cucm_calls_phones': {'sourcetype': 'cisco:cucm:phone',
                             'spec': {'handler': 'axl', 'url': '{url}/axl/', 'time': 'collected_at'}}}
