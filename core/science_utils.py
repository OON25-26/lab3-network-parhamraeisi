# Physical constants and science utilities

# Speed of light in vacuum (m/s)
SPEED_OF_LIGHT = 3e8

# Speed of light in fiber (2/3 of vacuum speed)
SPEED_OF_LIGHT_IN_FIBER = (2/3) * SPEED_OF_LIGHT


def calculate_latency(length, speed=SPEED_OF_LIGHT_IN_FIBER):
    """
    Calculate the latency for a given fiber length.
    
    Args:
        length: fiber length in meters
        speed: speed of light in the medium (default: fiber)
    
    Returns:
        float: latency in seconds
    """
    return length / speed


def calculate_noise_power(signal_power, length):
    """
    Calculate the noise power for a given signal power and fiber length.
    
    Args:
        signal_power: signal power in Watts
        length: fiber length in meters
    
    Returns:
        float: noise power in Watts
    """
    return 1e-9 * signal_power * length
