import numpy as np

def dropout(
    x: list,
    p: float = 0.5,
    rng: np.random.Generator = None,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Returns (output, dropout_pattern) as NumPy arrays matching the shape of x.
    """
    # Write code here

    x = np.array(x)
    
    if rng is not None:
        dropout_pattern = rng.random(x.shape) >= p 
    else: 
        dropout_pattern = np.random.random(x.shape) >= p
    dropout_pattern = dropout_pattern / (1-p)
    output = x * dropout_pattern
    
    return (output, dropout_pattern)

    
    