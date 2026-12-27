import numpy as np

def impute_missing(X: list, strategy: str = "mean") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as X.
    """
    # Write code here
    X_arr = np.asarray(X, dtype = float)

    X_fill = np.nanmean(X_arr, axis = 0, keepdims = True) if strategy == 'mean' else np.nanmedian(X_arr,axis = 0, keepdims = True)

    X_fill_n = np.where(np.isnan(X_fill), 0 ,X_fill)

    # if isinstance(X[0],int):
    #     X_arr = np.where(np.isnan(X_arr), X_fill[0], X_arr)
    # elif isinstance(X[0],list):
    #     for i in range(len(X)):
    #         for j in range(len(X[0])):
    #             if np.isnan(X_arr[i][j]):
    #                 X_arr[i][j] = X_fill[j]


    return np.where(np.isnan(X_arr), X_fill_n, X_arr)
    pass