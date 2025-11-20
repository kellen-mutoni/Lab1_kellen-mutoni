#!/bin/bash

if [ ! -d "archive" ]; then
    mkdir archive
fi

for file in *.csv; do
    if [ -f "$file" ]; then
        timestamp=$(date +"%Y%m%d-%H%M%S")
        base_name=$(basename "$file" .csv)
        new_name="$base_name-$timestamp.csv"
        
        echo "Archiving $file to $new_name" >> organizer.log
        cat "$file" >> organizer.log
        
        mv "$file" "archive/$new_name"
    fi
done