#!/bin/bash

echo "##fileformat=VCFv4.2" > pepper_snps.vcf
echo -e "#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO" >> pepper_snps.vcf

awk '{
    if ($1 ~ /^[0-9]+$/)
    print "chr1\t"$1"\t.\t"$2"\t"$3"\t.\tPASS\t."
}' pepper_snps.txt >> pepper_snps.vcf
