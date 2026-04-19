# Project Fix Task List

- [ ] Audit Project Structure and Dependencies <!-- id: 0 -->
    - [ ] Check `app.py` for errors <!-- id: 1 -->
    - [ ] Check `dataset_loader.py` and other loaders <!-- id: 2 -->
    - [ ] Run `test_audio_features.py` <!-- id: 3 -->
- [ ] Fix Identified Issues <!-- id: 4 -->
    - [ ] Refactor `dataset_loader.py` <!-- id: 8 -->
    - [ ] Refactor `dataset_loader_lung.py` <!-- id: 9 -->
    - [ ] Refactor `dataset_loader_mix.py` <!-- id: 10 -->
    - [ ] Update `train_model.py` <!-- id: 11 -->
    - [ ] Update `train_lung_model.py` <!-- id: 12 -->
    - [ ] Update `train_mix_model.py` <!-- id: 13 -->
    - [ ] Improve `app.py` robustness <!-- id: 14 -->
- [ ] Fix Environment <!-- id: 15 -->
    - [x] Create Python 3.10 venv <!-- id: 16 -->
    - [x] Install dependencies in new venv <!-- id: 17 -->
- [x] Verify Fixes <!-- id: 5 -->
    - [x] Run `app.py` successfully <!-- id: 6 -->
    - [x] Verify model loading and inference <!-- id: 7 -->
