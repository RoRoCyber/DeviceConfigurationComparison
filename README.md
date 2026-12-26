# DeviceConfigurationComparison


## Script purpose
Python script to compare a known-good device configuration against a batch list of device configurations, outputting a list of differences. This is useful for auditing scenarios, as to quickly identify what devices and settings that need to be brought into parity.


## How it works
The user runs the script using command-line arguments to specify the template device in .csv format, a batch list of devices that you want to compare, and optionally the name of the output file. The script will iterate through the batch file, comparing each cell against the known-good configuration and output the results into a new .csv (default name "misconfigurations.csv"). 

## Usage
```python3 compareConfig.py -o misconfigurationOutput.csv goodConfig.csv batchConfig.csv```

## Example input / output

### Known-good / baseline:
```
Device Number,Whitelisting,Open Ports,Firewall,TLS Version,Remote Access,MFA,Auto Updates,Firmware Version,Logging,Log Level,Log Retention Days,Session Timeout Minutes,Max Failed Logins,USB Access,Disk Encryption,Default Credentials,Network Protocol,DNS Servers,NTP Server
Device 1,Enabled,8443,Enabled,1.3,Disabled,Enabled,Enabled,3.8.2,Enabled,INFO,90,15,5,Disabled,Enabled,Disabled,HTTPS,"192.0.2.53,192.0.2.54",ntp.example.com
```

### Batch File
```
Device Number,Whitelisting,Open Ports,Firewall,TLS Version,Remote Access,MFA,Auto Updates,Firmware Version,Logging,Log Level,Log Retention Days,Session Timeout Minutes,Max Failed Logins,USB Access,Disk Encryption,Default Credentials,Network Protocol,DNS Servers,NTP Server
Device 1,Enabled,8443,Enabled,1.3,Disabled,Enabled,Enabled,3.8.2,Enabled,INFO,90,15,5,Disabled,Enabled,Disabled,HTTPS,"192.0.2.53,192.0.2.54",ntp.example.com
Device 2,Disabled,"8080,8443,443",Enabled,1.3,Disabled,Enabled,Enabled,3.8.2,Enabled,INFO,90,15,5,Disabled,Enabled,Disabled,HTTPS,"192.0.2.53,192.0.2.54",ntp.example.com
Device 3,Disabled,8443,Enabled,1.3,Disabled,Enabled,Enabled,3.8.1,Disabled,INFO,90,15,5,Disabled,Enabled,Disabled,HTTPS,"192.0.2.53,192.0.2.54",ntp.example.com
Device 4,Enabled,8443,Disabled,1.3,Disabled,Enabled,Enabled,3.8.2,Enabled,INFO,90,15,5,Enabled,Enabled,Disabled,HTTPS,192.0.2.53,ntp.example.com
Device 5,Enabled,8443,Enabled,1.3,Disabled,Enabled,Enabled,3.8.2,Enabled,INFO,90,15,5,Disabled,Enabled,Disabled,HTTP,"192.0.2.53,192.0.2.54",ntp.example.com
```

### Output
```
Device,Setting,Actual,Expected
Device 2,Whitelisting,Disabled,Enabled
Device 2,Open Ports,"8080,8443,443",8443
Device 3,Whitelisting,Disabled,Enabled
Device 3,Firmware Version,3.8.1,3.8.2
Device 3,Logging,Disabled,Enabled
Device 4,Firewall,Disabled,Enabled
Device 4,USB Access,Enabled,Disabled
Device 4,DNS Servers,192.0.2.53,"192.0.2.53,192.0.2.54"
Device 5,Network Protocol,HTTP,HTTPS
```


## Improvements you would make
Currently this file compares all settings on all devices. If there is a setting that is intentionally different between devices, it is still labelled as a misconfiguration. A potential improvement would be to introduce an optional command-line argument allowing users to specify which configuration settings to compare, while keeping the default behavior at comparing all settings. 
