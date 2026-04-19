# Tasks

- [x] Research current implementation and performance
    - [x] Analyze `train_model.py` and `train_lung_model.py`
    - [x] Analyze `dataset_loader.py` and `dataset_loader_lung.py`
    - [x] Check current evaluation metrics in `evaluate_all.py`
- [x] Propose accuracy improvements
    - [x] Identify architecture enhancements (e.g., deeper CNN, optimized BiLSTM)
    - [x] Identify feature extraction improvements (e.g., additional features like MFCC delta/delta-delta, spectral features)
    - [x] Identify hyperparameter tuning opportunities
- [x] Implementation Stage 2: Road to 90% Accuracy
    - [x] Implement windowed segmentation in `dataset_loader.py` and `dataset_loader_lung.py`
    - [x] Implement K-Fold Cross Validation in training scripts
    - [x] Implement Ensemble Inference in `app.py`
    - [x] Achieve >85% average accuracy across folds
- [x] Implement and verify improvements
    - [x] Create `audio_augmentor.py`
    - [x] Update dataset loaders with new features and augmentation
    - [x] Update training scripts with optimized architecture and callbacks
    - [x] Verify improvements with `evaluate_all.py`
