“SNPs between the pepper accession (p15_bp_acc_4226) and the reference genome were identified using MUMmer by aligning sequences and extracting nucleotide differences.”
(agat_new) (myenv) fc@fc-Precision-7820-Tower:~/Documents/maimoona/snp$ conda install -c bioconda mummer
Retrieving notices: done
Channels:
 - bioconda
 - defaults
Platform: linux-64
Collecting package metadata (repodata.json): done
Solving environment: done

## Package Plan ##

  environment location: /home/fc/anaconda3/envs/agat_new

  added / updated specs:
    - mummer


The following packages will be downloaded:

    package                    |            build
    ---------------------------|-----------------
    mummer-3.23                |pl5321h503566f_21         3.3 MB  bioconda
    ------------------------------------------------------------
                                           Total:         3.3 MB

The following NEW packages will be INSTALLED:

  mummer             bioconda/linux-64::mummer-3.23-pl5321h503566f_21 


Proceed ([y]/n)? y


Downloading and Extracting Packages:
                                                                                                                                                                                                            
Preparing transaction: done
Verifying transaction: done
Executing transaction: done
(agat_new) (myenv) fc@fc-Precision-7820-Tower:~/Documents/maimoona/snp$ nucmer Piper_nigrum_reference_genome.fasta p15_bp_acc_4226.fasta -p pepper_alignment
1: PREPARING DATA
2,3: RUNNING mummer AND CREATING CLUSTERS
# reading input file "pepper_alignment.ntref" of length 1675999
# construct suffix tree for sequence of length 1675999
# (maximum reference length is 2305843009213693948)
# (maximum query length is 18446744073709551615)
# process 16759 characters per dot
#....................................................................................................
# CONSTRUCTIONTIME /home/fc/anaconda3/envs/agat_new/opt/mummer-3.23/mummer pepper_alignment.ntref 0.70
# reading input file "/home/fc/Documents/maimoona/snp/p15_bp_acc_4226.fasta" of length 1673420
# matching query-file "/home/fc/Documents/maimoona/snp/p15_bp_acc_4226.fasta"
# against subject-file "pepper_alignment.ntref"
# COMPLETETIME /home/fc/anaconda3/envs/agat_new/opt/mummer-3.23/mummer pepper_alignment.ntref 2.42
# SPACE /home/fc/anaconda3/envs/agat_new/opt/mummer-3.23/mummer pepper_alignment.ntref 3.25
4: FINISHING DATA
(agat_new) (myenv) fc@fc-Precision-7820-Tower:~/Documents/maimoona/snp$ delta-filter -1 pepper_alignment.delta > pepper_filtered.delta
(agat_new) (myenv) fc@fc-Precision-7820-Tower:~/Documents/maimoona/snp$ show-snps -Clr pepper_filtered.delta > pepper_snps.txt
(agat_new) (myenv) fc@fc-Precision-7820-Tower:~/Documents/maimoona/snp$ cat pepper_snps.txt | less

[12]+  Stopped                 cat pepper_snps.txt | less
