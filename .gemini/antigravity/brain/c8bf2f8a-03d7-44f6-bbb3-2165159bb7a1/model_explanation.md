# Model Accuracy & Variability Explanation

## 1. How the Model Achieves High Accuracy

Our model achieves its accuracy by using a **Hybrid Architecture** that combines two powerful Deep Learning techniques: **CNN (Convolutional Neural Networks)** and **LSTM (Long Short-Term Memory)**.

### Step 1: Seeing Sound as an Image (Mel Spectrogram)
Before the model sees the audio, we convert the raw sound waves into a **Mel Spectrogram**.
-   **What it is:** A visual representation of the audio where:
    -   **X-axis:** Time
    -   **Y-axis:** Frequency (Pitch)
    -   **Color:** Loudness
-   **Why we do this:** This allows us to treat audio classification as an **Image Classification** problem.

### Step 2: Feature Extraction (CNN Layers)
The **CNN (Convolutional Neural Network)** layers act as the "eyes" of the model.
-   **Role:** They scan the spectrogram image to find local patterns.
-   **What they find:** They detect specific features like the "lub-dub" peaks of a heart sound or the high-frequency "crackle" of a lung sound.
-   **Technical Detail:** We use 2 blocks of `Conv2D` layers followed by `MaxPooling` to condense this information into a rich feature map.

### Step 3: Temporal Analysis (BiLSTM Layers)
The **BiLSTM (Bidirectional Long Short-Term Memory)** layers act as the "memory" of the model.
-   **Role:** While CNNs look at specific *moments*, LSTMs look at the *sequence* of events over time.
-   **Why it's crucial:** A heartbeat is rhythmic. The LSTM analyzes the *timing* between beats.
-   **Bidirectional:** It looks at the sequence both forwards and backwards to understand the full context of the audio clip.

### Step 4: Decision Making (Dense Layer)
The final `Dense` layer takes all the features (visual patterns from CNN + rhythmic patterns from LSTM) and makes a final Probability score (0 to 1).
-   **0.0 - 0.5:** Normal
-   **0.5 - 1.0:** Abnormal

---

## 2. Why the Accuracy Varies Each Run

It is standard behavior for Deep Learning models to have slightly different accuracy scores (e.g., 94.2% one run, 95.5% the next) every time they are trained. This is due to **Non-Determinism** in three key areas:

### Factor 1: Data Loading Order (The "Shuffle" Effect)
-   **The Mechanism:** When the computer reads thousands of files from a hard drive (`os.listdir`), the Operating System lists them in an arbitrary order.
-   **The Consequence:** We split our data into **80% Training** and **20% Testing**.
    -   **Run A:** The "Testing" set might accidentally contain easier, clearer audio files. **Result:** Higher Accuracy.
    -   **Run B:** The file order changes. The "Testing" set now contains noisier, harder audio files. **Result:** Slightly Lower Accuracy.
-   **Analogy:** It’s like shuffling a deck of cards before dealing a hand. You get a different "hand" (test set) every time.

### Factor 2: Random Initialization (The "Butterfly Effect")
-   **The Mechanism:** Neural Networks start as a blank slate with **random weights** (tiny random numbers).
-   **The Consequence:** The model starts its learning journey from a different random point on the map every time.
-   **Result:** Even if the destination is roughly the same (a good model), the exact path taken is different. One version might become slightly better at detecting "murmurs" while another becomes slightly better at "artifacts," leading to small differences in the final score.

### Factor 3: GPU Parallelism (Floating Point Math)
-   **The Mechanism:** To train fast, the GPU performs thousands of calculations simultaneously (in parallel).
-   **The Consequence:** The order in which these calculations finish varies by nanoseconds.
-   **Result:** In computers, `(A + B) + C` is not *exactly* the same as `A + (B + C)` due to tiny rounding errors (0.00000001 difference). Over millions of calculations, these tiny differences accumulate, leading to a unique model every time.

### Conclusion
The variation in accuracy proves that the model is **learning dynamically** from the data rather than just memorizing a fixed sequence. A stable range of accuracy (e.g., ±2%) is a sign of a healthy, robust model.
