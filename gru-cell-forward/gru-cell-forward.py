import numpy as np

def gru_cell_forward(x: list, h_prev: list, params: dict) -> np.ndarray:
    """
    Returns the updated hidden state as a NumPy array matching the shape of h_prev.
    """
    # Write code here
    def sigmoid(x):
        return 1/(1 + np.exp(-x))
    def tanh(x):
        return (np.exp(x) - np.exp(-x))/(np.exp(x) + np.exp(-x))
    x = np.array(x)
    h_prev = np.array(h_prev)
    z = sigmoid(x@params["Wz"] + h_prev@params["Uz"] + params["bz"])
    r = sigmoid(x@params["Wr"] + h_prev@params["Ur"] + params["br"])
    h_pred = tanh(x@params["Wh"] + (r*h_prev)@params["Uh"] + params["bh"])
    h = (1-z)*h_prev + z*h_pred
    return h
    pass