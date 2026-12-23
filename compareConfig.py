# Usage:
# Compares a known-good device configuration against a batch list of device configurations, outputting a list of differences.

# Input file formatting:
  # GoodConfig.csv
      # Device Number,Whitelisting,[...],NTP Server
      # Device 1,Enabled,[...],ntp.example.com
  # BatchConfig.csv
      # Device Number,Whitelisting,[...],NTP Server
      # Device 1,Enabled,[...],ntp.example.com
      # Device 2,Disabled,[...],wrongNTP.example.com

# Output file formatting:
    # Device,Setting,Actual,Expected
    # Device 2,Whitelisting,Disabled,Enabled
    # Device 2,NTP Server,wrongNTP.example.com,ntp.example.com

# How to use:
    # Default: python3 compareConfig.py goodConfig.csv batchConfig.csv
    # Optional, specify output: python3 compareConfig.py -o outputfile.csv goodConfig.csv batchConfig.csv

import sys
import csv
import argparse

# CLI Arguments.
parser=argparse.ArgumentParser(description="Compares a known-good device configuration against a batch list of device configurations, outputting a list of differences.", epilog="Example: python3 compareConfig.py -o misconfigurations.csv goodConfig.csv batchConfig.csv")

parser.add_argument("goodConfig", help="Path to baseline device settings (eg: goodConfig.csv)")
parser.add_argument("batchConfig", help="Path to batch list of device settings (eg: batchConfig.csv)")
parser.add_argument("-o", "--output", default="misconfigurations.csv", help="Output CSV path (default: misconfigurations.csv)")
args = parser.parse_args()

# Open the good configuration, batch configuration, output file.
with open(args.goodConfig, mode='r', newline='', encoding='utf-8') as goodFile, open(args.batchConfig, mode='r', newline='', encoding='utf-8') as batchFile, open(args.output, mode='w', newline='', encoding='utf-8') as outputFile:
    goodReader = csv.reader(goodFile)
    batchReader = csv.reader(batchFile)
    outputWriter = csv.writer(outputFile)

    goodHeader = next(goodReader)
    batchHeader = next(batchReader)
    if goodHeader != batchHeader:
        print("The headers do not match between the good configuration and batch configuration. Exiting.")
        sys.exit(1)

    goodConfig = next(goodReader)
    outputWriter.writerow(['Device','Setting','Actual','Expected'])

# Iterate through the batch file, compare each field to the known-good field, append the output file if there's a mismatch.
    for row in batchReader:
        for x in range(1,len(row)):
            if len(row) != len(batchHeader):
                print("Unexpected row length for", row[0],". Data must be normalized. Exiting.")
                sys.exit(1)
            if row[x] != goodConfig[x]:
                outputValue=(row[0], goodHeader[x], row[x], goodConfig[x])
                outputWriter.writerow(outputValue)
