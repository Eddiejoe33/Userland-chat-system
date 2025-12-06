#!/bin/bash

# Path to your CSV file
CSV_PATH="/home/userland/today_matches.csv"

# Get today's date
TODAY=$(date +'%d/%m/%Y')

# Print basketball matches for today
MATCHES=$(awk -F, -v today="$TODAY" '$1 == today && $3 == "Basketball" {print $2}' "$CSV_PATH")

if [ -z "$MATCHES" ]; then
    echo "No matches today."
else
    echo "Today's basketball matches:"
    echo "$MATCHES"
fi
