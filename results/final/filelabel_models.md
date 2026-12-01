# Check 1 with three models: file-name vs evidence/Zeek labels

Script: src/analysis/final_filelabel_models.py (seed 0). Same data, splits and FPR definition as src/analysis/final_filelabel.py; the decision-tree rows reproduce results/final/filelabel_decomposition.md. Random forest and gradient boosting use the settings of train_baseline.models().

## A. Temporal split

| dataset     | model                    | trained on   |   FPR background |   FPR benign capture(s) |
|:------------|:-------------------------|:-------------|-----------------:|------------------------:|
| CIC-IoT2023 | decision tree (deployed) | file         |           0.8607 |                  0.309  |
| CIC-IoT2023 | decision tree (deployed) | evidence     |           0.0488 |                  0.0095 |
| CIC-IoT2023 | random forest            | file         |           0.8568 |                  0.2546 |
| CIC-IoT2023 | random forest            | evidence     |           0.0473 |                  0.0077 |
| CIC-IoT2023 | hist. gradient boosting  | file         |           0.8715 |                  0.2838 |
| CIC-IoT2023 | hist. gradient boosting  | evidence     |           0.0866 |                  0.0303 |
| IoT-23      | decision tree (deployed) | file         |           0.9997 |                  0.0454 |
| IoT-23      | decision tree (deployed) | Zeek         |           0.0345 |                  0.0018 |
| IoT-23      | random forest            | file         |           0.9997 |                  0.0343 |
| IoT-23      | random forest            | Zeek         |           0.0342 |                  0      |
| IoT-23      | hist. gradient boosting  | file         |           0.9995 |                  0.0233 |
| IoT-23      | hist. gradient boosting  | Zeek         |           0.0349 |                  0.0022 |

## B. Leave-one-capture-out: ranges

| dataset     | model                    | group          |   captures | FPR file    | FPR evidence/Zeek   | captures where file > evidence/Zeek   |
|:------------|:-------------------------|:---------------|-----------:|:------------|:--------------------|:--------------------------------------|
| CIC-IoT2023 | decision tree (deployed) | benign capture |          1 | n/a         | 0.016-0.016         | 0/0                                   |
| CIC-IoT2023 | decision tree (deployed) | attack capture |          9 | 0.715-0.889 | 0.005-0.049         | 9/9                                   |
| CIC-IoT2023 | random forest            | benign capture |          1 | n/a         | 0.013-0.013         | 0/0                                   |
| CIC-IoT2023 | random forest            | attack capture |          9 | 0.696-0.885 | 0.002-0.029         | 9/9                                   |
| CIC-IoT2023 | hist. gradient boosting  | benign capture |          1 | n/a         | 0.070-0.070         | 0/0                                   |
| CIC-IoT2023 | hist. gradient boosting  | attack capture |          9 | 0.689-0.934 | 0.007-0.139         | 9/9                                   |
| IoT-23      | decision tree (deployed) | benign capture |          3 | 0.439-0.660 | 0.000-0.182         | 3/3                                   |
| IoT-23      | decision tree (deployed) | attack capture |          7 | 0.094-1.000 | 0.000-0.491         | 7/7                                   |
| IoT-23      | random forest            | benign capture |          3 | 0.330-0.510 | 0.000-0.139         | 3/3                                   |
| IoT-23      | random forest            | attack capture |          7 | 0.907-1.000 | 0.000-0.479         | 7/7                                   |
| IoT-23      | hist. gradient boosting  | benign capture |          3 | 0.053-0.342 | 0.006-0.155         | 2/3                                   |
| IoT-23      | hist. gradient boosting  | attack capture |          7 | 0.641-1.000 | 0.000-0.494         | 7/7                                   |

## B. Leave-one-capture-out: per capture

| dataset     | model                    | held-out capture                  | group          |   Benign flows | FPR file                    |   FPR evidence/Zeek |
|:------------|:-------------------------|:----------------------------------|:---------------|---------------:|:----------------------------|--------------------:|
| CIC-IoT2023 | decision tree (deployed) | Benign_Final                      | benign capture |          46231 | 1.0 (no Benign in training) |              0.0157 |
| CIC-IoT2023 | decision tree (deployed) | CommandInjection                  | attack capture |           5541 | 0.8894                      |              0.0108 |
| CIC-IoT2023 | decision tree (deployed) | DDoS-SYN_Flood                    | attack capture |            409 | 0.8802                      |              0.0489 |
| CIC-IoT2023 | decision tree (deployed) | DictionaryBruteForce              | attack capture |          10744 | 0.8388                      |              0.0128 |
| CIC-IoT2023 | decision tree (deployed) | DoS-HTTP_Flood                    | attack capture |          11791 | 0.7985                      |              0.0129 |
| CIC-IoT2023 | decision tree (deployed) | MITM-ArpSpoofing                  | attack capture |          11910 | 0.7153                      |              0.0053 |
| CIC-IoT2023 | decision tree (deployed) | Mirai-udpplain                    | attack capture |            612 | 0.8056                      |              0.0131 |
| CIC-IoT2023 | decision tree (deployed) | Recon-PortScan                    | attack capture |          61921 | 0.7309                      |              0.0167 |
| CIC-IoT2023 | decision tree (deployed) | SqlInjection                      | attack capture |           7002 | 0.8608                      |              0.0111 |
| CIC-IoT2023 | decision tree (deployed) | XSS                               | attack capture |           4915 | 0.8144                      |              0.0126 |
| CIC-IoT2023 | random forest            | Benign_Final                      | benign capture |          46231 | 1.0 (no Benign in training) |              0.0131 |
| CIC-IoT2023 | random forest            | CommandInjection                  | attack capture |           5541 | 0.8704                      |              0.0081 |
| CIC-IoT2023 | random forest            | DDoS-SYN_Flood                    | attack capture |            409 | 0.8851                      |              0.0293 |
| CIC-IoT2023 | random forest            | DictionaryBruteForce              | attack capture |          10744 | 0.8276                      |              0.0106 |
| CIC-IoT2023 | random forest            | DoS-HTTP_Flood                    | attack capture |          11791 | 0.8568                      |              0.0024 |
| CIC-IoT2023 | random forest            | MITM-ArpSpoofing                  | attack capture |          11910 | 0.7149                      |              0.0041 |
| CIC-IoT2023 | random forest            | Mirai-udpplain                    | attack capture |            612 | 0.8513                      |              0.0114 |
| CIC-IoT2023 | random forest            | Recon-PortScan                    | attack capture |          61921 | 0.696                       |              0.0095 |
| CIC-IoT2023 | random forest            | SqlInjection                      | attack capture |           7002 | 0.8465                      |              0.0103 |
| CIC-IoT2023 | random forest            | XSS                               | attack capture |           4915 | 0.7998                      |              0.0102 |
| CIC-IoT2023 | hist. gradient boosting  | Benign_Final                      | benign capture |          46231 | 1.0 (no Benign in training) |              0.0704 |
| CIC-IoT2023 | hist. gradient boosting  | CommandInjection                  | attack capture |           5541 | 0.8435                      |              0.0328 |
| CIC-IoT2023 | hist. gradient boosting  | DDoS-SYN_Flood                    | attack capture |            409 | 0.934                       |              0.1394 |
| CIC-IoT2023 | hist. gradient boosting  | DictionaryBruteForce              | attack capture |          10744 | 0.8087                      |              0.0387 |
| CIC-IoT2023 | hist. gradient boosting  | DoS-HTTP_Flood                    | attack capture |          11791 | 0.7853                      |              0.0529 |
| CIC-IoT2023 | hist. gradient boosting  | MITM-ArpSpoofing                  | attack capture |          11910 | 0.6889                      |              0.0067 |
| CIC-IoT2023 | hist. gradient boosting  | Mirai-udpplain                    | attack capture |            612 | 0.8333                      |              0.0507 |
| CIC-IoT2023 | hist. gradient boosting  | Recon-PortScan                    | attack capture |          61921 | 0.8268                      |              0.0701 |
| CIC-IoT2023 | hist. gradient boosting  | SqlInjection                      | attack capture |           7002 | 0.8298                      |              0.0391 |
| CIC-IoT2023 | hist. gradient boosting  | XSS                               | attack capture |           4915 | 0.8513                      |              0.0323 |
| IoT-23      | decision tree (deployed) | CTU-Honeypot-Capture-4-1          | benign capture |           4577 | 0.6598                      |              0.1584 |
| IoT-23      | decision tree (deployed) | CTU-Honeypot-Capture-5-1          | benign capture |           2676 | 0.4387                      |              0.182  |
| IoT-23      | decision tree (deployed) | CTU-Honeypot-Capture-7-1-Somfy-01 | benign capture |            321 | 0.4673                      |              0      |
| IoT-23      | decision tree (deployed) | CTU-IoT-Malware-Capture-1-1       | attack capture |         441292 | 0.0941                      |              0.0331 |
| IoT-23      | decision tree (deployed) | CTU-IoT-Malware-Capture-20-1      | attack capture |           3209 | 0.9891                      |              0      |
| IoT-23      | decision tree (deployed) | CTU-IoT-Malware-Capture-21-1      | attack capture |           3293 | 0.9939                      |              0.0003 |
| IoT-23      | decision tree (deployed) | CTU-IoT-Malware-Capture-3-1       | attack capture |           4865 | 0.8892                      |              0.4915 |
| IoT-23      | decision tree (deployed) | CTU-IoT-Malware-Capture-34-1      | attack capture |           1901 | 0.9811                      |              0.0205 |
| IoT-23      | decision tree (deployed) | CTU-IoT-Malware-Capture-42-1      | attack capture |           4260 | 0.6448                      |              0.42   |
| IoT-23      | decision tree (deployed) | CTU-IoT-Malware-Capture-8-1       | attack capture |           2181 | 0.9995                      |              0      |
| IoT-23      | random forest            | CTU-Honeypot-Capture-4-1          | benign capture |           4577 | 0.5104                      |              0.1392 |
| IoT-23      | random forest            | CTU-Honeypot-Capture-5-1          | benign capture |           2676 | 0.4197                      |              0.0882 |
| IoT-23      | random forest            | CTU-Honeypot-Capture-7-1-Somfy-01 | benign capture |            321 | 0.3302                      |              0      |
| IoT-23      | random forest            | CTU-IoT-Malware-Capture-1-1       | attack capture |         441292 | 0.9998                      |              0.033  |
| IoT-23      | random forest            | CTU-IoT-Malware-Capture-20-1      | attack capture |           3209 | 0.9897                      |              0      |
| IoT-23      | random forest            | CTU-IoT-Malware-Capture-21-1      | attack capture |           3293 | 0.9973                      |              0      |
| IoT-23      | random forest            | CTU-IoT-Malware-Capture-3-1       | attack capture |           4865 | 0.9073                      |              0.4789 |
| IoT-23      | random forest            | CTU-IoT-Malware-Capture-34-1      | attack capture |           1901 | 0.989                       |              0.021  |
| IoT-23      | random forest            | CTU-IoT-Malware-Capture-42-1      | attack capture |           4260 | 0.9817                      |              0.4209 |
| IoT-23      | random forest            | CTU-IoT-Malware-Capture-8-1       | attack capture |           2181 | 0.9995                      |              0      |
| IoT-23      | hist. gradient boosting  | CTU-Honeypot-Capture-4-1          | benign capture |           4577 | 0.0531                      |              0.1547 |
| IoT-23      | hist. gradient boosting  | CTU-Honeypot-Capture-5-1          | benign capture |           2676 | 0.3419                      |              0.1413 |
| IoT-23      | hist. gradient boosting  | CTU-Honeypot-Capture-7-1-Somfy-01 | benign capture |            321 | 0.1713                      |              0.0062 |
| IoT-23      | hist. gradient boosting  | CTU-IoT-Malware-Capture-1-1       | attack capture |         441292 | 0.9998                      |              0.033  |
| IoT-23      | hist. gradient boosting  | CTU-IoT-Malware-Capture-20-1      | attack capture |           3209 | 0.9804                      |              0      |
| IoT-23      | hist. gradient boosting  | CTU-IoT-Malware-Capture-21-1      | attack capture |           3293 | 0.9869                      |              0      |
| IoT-23      | hist. gradient boosting  | CTU-IoT-Malware-Capture-3-1       | attack capture |           4865 | 0.8417                      |              0.4937 |
| IoT-23      | hist. gradient boosting  | CTU-IoT-Malware-Capture-34-1      | attack capture |           1901 | 0.97                        |              0.0216 |
| IoT-23      | hist. gradient boosting  | CTU-IoT-Malware-Capture-42-1      | attack capture |           4260 | 0.6408                      |              0.4279 |
| IoT-23      | hist. gradient boosting  | CTU-IoT-Malware-Capture-8-1       | attack capture |           2181 | 0.9991                      |              0      |

Runtime: 142.6 min.
