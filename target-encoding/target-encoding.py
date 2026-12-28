import numpy as np 

def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    # Write code here
    # cat_arr = np.array(categories)
    # targ_arr = np.asarray(targets, dtype = float)

    # dict = {}

    # for i in range(len(cat_arr)):
    #     if cat_arr[i] not in dict:
    #         dict[cat_arr[i]] = []
    #     dict[cat_arr[i]].append(targ_arr[i])

    # for key,item in dict.items():
    #     dict[key] = np.mean(item)

    # ans = [dict[cat] for cat in cat_arr]
    
    # return ans
    cat_arr = np.asarray(categories)
    targ_arr = np.asarray(targets, dtype=float)

    unique, inverse = np.unique(cat_arr, return_inverse=True)

    sums = np.bincount(inverse, weights=targ_arr)
    counts = np.bincount(inverse)

    means = sums / counts

    return means[inverse]
    pass