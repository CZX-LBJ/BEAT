# BEAT

**Band-power Experts with Attention and Time**

BEAT estimates self-reported exertion on the Borg 6–20 scale during repeated shoulder internal rotation. It uses six channels of surface electromyography (sEMG) and the time elapsed since the task began.

Each ten-second window contains ten frames. BEAT keeps four band-power ratios per channel in each frame. A temporal convolution mixes the channels and bands. Multi-head attention operates on ten frame tokens and one elapsed-time token. A separate time gate weights the predictions of four regression experts.

## Availability

This pre-submission release contains the README and license only. We plan to add a test implementation one to three days after manuscript submission. Participant data and scripts for training, ablation studies, statistical analysis and plotting are outside the scope of this release.

## License

[MIT License](LICENSE)
