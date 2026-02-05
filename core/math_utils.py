import math


def calculate_distance(pos1, pos2):
    """
    Calculate the Euclidean distance between two positions.
    
    Args:
        pos1: tuple (x1, y1)
        pos2: tuple (x2, y2)
    
    Returns:
        float: distance between the two positions
    """
    x1, y1 = pos1
    x2, y2 = pos2
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def calculate_snr_db(signal_power, noise_power):
    """
    Calculate the Signal-to-Noise Ratio in decibels.
    
    Args:
        signal_power: signal power in Watts
        noise_power: noise power in Watts
    
    Returns:
        float: SNR in dB
    """
    return 10 * math.log10(signal_power / noise_power)
