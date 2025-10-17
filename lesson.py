from math import log
#计算给定数据香浓熵
def cal_shannon_ent(dataset):
    num_entries = len(dataset)
    labels_counts={}
    for feat_vec in dataset:
        current_label = feat_vec[-1]
        if current_label not in labels_counts.key():
            labels_counts[current_label] = 0
        labels_counts[current_label] +=1

        print ('类别统计：',labels_counts)
    shannon_ent = 0.0
    for key in labels_counts:
        prob = float(labels_counts[key])/num_entries
        shannon_ent -= prob*log(prob,2)
    return shannon_ent
#按照给定特征划分数据集
def 