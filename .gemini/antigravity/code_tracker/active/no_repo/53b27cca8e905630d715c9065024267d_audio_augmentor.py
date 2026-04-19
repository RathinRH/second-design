±import numpy as np
import librosa

def add_noise(data, noise_factor=0.005):
    """Adds white noise to the audio signal."""
    noise = np.random.randn(len(data))
    augmented_data = data + noise_factor * noise
    # Cast back to same type
    augmented_data = augmented_data.astype(type(data[0]))
    return augmented_data

def shift_time(data, sampling_rate, shift_max=0.2, shift_direction='both'):
    """Shifts the audio signal in time."""
    shift = np.random.randint(sampling_rate * shift_max)
    if shift_direction == 'right':
        shift = -shift
    elif shift_direction == 'both':
        direction = np.random.randint(0, 2)
        if direction == 1:
            shift = -shift
    
    if shift > 0:
        augmented_data = np.pad(data, (shift, 0), mode='constant')[:-shift]
    else:
        augmented_data = np.pad(data, (0, -shift), mode='constant')[-shift:]
        
    return augmented_data

def change_pitch(data, sampling_rate, pitch_factor=2):
    """Changes the pitch of the audio signal."""
    return librosa.effects.pitch_shift(data, sr=sampling_rate, n_steps=pitch_factor)

def change_speed(data, speed_factor=1.1):
    """Changes the speed of the audio signal."""
    return librosa.effects.time_stretch(data, rate=speed_factor)

def apply_random_augmentations(data, sampling_rate, p=0.5):
    """Applies a random selection of augmentations with probability p."""
    augmented_data = data.copy()
    
    # 1. Noise
    if np.random.rand() < p:
        augmented_data = add_noise(augmented_data)
        
    # 2. Time Shift
    if np.random.rand() < p:
        augmented_data = shift_time(augmented_data, sampling_rate)
        
    # 3. Pitch Shift (Slightly conservative)
    if np.random.rand() < p:
        # Steps between -2 and 2
        steps = np.random.uniform(-2, 2)
        augmented_data = change_pitch(augmented_data, sampling_rate, pitch_factor=steps)
        
    # 4. Speed (Slightly conservative)
    if np.random.rand() < p:
        # Rate between 0.9 and 1.1
        rate = np.random.uniform(0.9, 1.1)
        augmented_data = change_speed(augmented_data, speed_factor=rate)
        
    return augmented_data
±*cascade082\file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/audio_augmentor.py