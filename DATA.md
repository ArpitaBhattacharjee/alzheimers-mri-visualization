# Getting the data

## Already in this repository

`data/oasis.xlsx` — the OASIS-1 clinical and demographic table.
Figures 1 to 5 reproduce from this alone. Nothing to download.

## Not in this repository

Figures 6 and 7 read MRI volumes and FSL tissue segmentations from the OASIS-1
disc archives. Each disc is about 1.5 GB compressed, so they are too large for
GitHub. This project used discs 1 to 5 (94 subjects with a dementia rating).

### Direct downloads

- https://download.nrg.wustl.edu/data/oasis_cross-sectional_disc1.tar.gz
- - https://download.nrg.wustl.edu/data/oasis_cross-sectional_disc2.tar.gz
  - - https://download.nrg.wustl.edu/data/oasis_cross-sectional_disc3.tar.gz
    - - https://download.nrg.wustl.edu/data/oasis_cross-sectional_disc4.tar.gz
      - - https://download.nrg.wustl.edu/data/oasis_cross-sectional_disc5.tar.gz
       
        - Discs 6 to 12 exist if you ever want all 416 subjects; replace the number in
       
        - the URL. The FSL FAST tissue segmentations are inside each subject's `FSL_SEG`
       
        - folder within these archives, so there is nothing separate to fetch.
       
      - ### Download and extract in one go
    - From the root of this repository, on macOS or Linux:
  - ```bash
  mkdir -p data && cd data
  for n in 1 2 3 4 5; do
    curl -O "https://download.nrg.wustl.edu/data/oasis_cross-sectional_disc${n}.tar.gz"
    tar xzf "oasis_cross-sectional_disc${n}.tar.gz"
    rm "oasis_cross-sectional_disc${n}.tar.gz"
  done
  ```

  Allow about 7.5 GB of download and roughly 20 GB once extracted.

  ### Check the paths

  After extracting, these should both exist:

  ```
  data/disc1/OAS1_0001_MR1/PROCESSED/MPRAGE/T88_111/OAS1_0001_MR1_mpr_n4_anon_111_t88_masked_gfc.img
  data/disc1/OAS1_0001_MR1/FSL_SEG/OAS1_0001_MR1_mpr_n4_anon_111_t88_masked_gfc_fseg.img
  ```

  If they do, run the notebook top to bottom and every figure will rebuild.
  `.gitignore` already excludes `data/disc*/`, so the images will not be committed.

  ## Source and terms

  Clinical spreadsheet and reliability data are on the
  [OASIS-1 page](https://sites.wustl.edu/oasisbrains/home/oasis-1/).

  OASIS-1 is free for academic, non-commercial use with acknowledgement. Cite:

  > Marcus, D. S., Wang, T. H., Parker, J., Csernansky, J. G., Morris, J. C., and
  > Buckner, R. L. (2007). Open Access Series of Imaging Studies (OASIS):
  > Cross-Sectional MRI Data in Young, Middle Aged, Nondemented, and Demented
  > Older Adults. *Journal of Cognitive Neuroscience*, 19(9), 1498–1507.
  
