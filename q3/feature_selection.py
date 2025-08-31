import numpy as np
from sklearn.feature_selection import chi2
import sys

CORRELATION_THRESHOLD = 0.95

indices_to_remove = []


def get_redundant_features(X):

    ### get feature indices that have absolute correlation > THRESHOLD with another feature

    correlation_matrix = np.corrcoef(X, rowvar = False)
    correlated_features = np.argwhere((np.triu(correlation_matrix, 1) > CORRELATION_THRESHOLD) | (np.triu(correlation_matrix, 1) < -1 * CORRELATION_THRESHOLD))

    for i, j in correlated_features:
        if(i not in indices_to_remove and j not in indices_to_remove):
            indices_to_remove.append(j)



def get_irrelevant_features(X, y, k=100):

    ### get feature indices that have low chi2 values wrt labels

    chivalues, pvalues = chi2(X, y)
    indices_by_importance = np.argsort(chivalues)
    # print(indices_by_importance)
    total_indices_to_remove = max(0, X.shape[1] - k)

    for i in range(0, len(pvalues)):
        if(pvalues[i] > 0.05 and i not in indices_to_remove):
            indices_to_remove.append(i)

    i = 0
    while(len(indices_to_remove) < total_indices_to_remove and i < len(chivalues)):
        if(indices_by_importance[i].item() not in indices_to_remove):
            indices_to_remove.append(indices_by_importance[i].item())
        i += 1


if __name__ == '__main__':
    args = sys.argv[1:]
    FEATURE_PATH = './binary_matrix.npy'
    LABEL_PATH = args[0]

    X = np.load(FEATURE_PATH)
    y = np.loadtxt(LABEL_PATH)

    get_redundant_features(X)
    get_irrelevant_features(X, y, k = 100)

    np.save('./irrelevant_features.npy', np.array(indices_to_remove))  



