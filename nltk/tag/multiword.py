def merge_multiword_labels(original_tokens, expanded_tokens, expanded_labels, mapping):

    #creates list for each word
    merged = [[] for _ in original_tokens]

    #loop and group labels by word index
    for label, orig_idx in zip(expanded_labels, mapping):
        merged[orig_idx].append(label)

    final_labels = []

    for group in merged:
        unique = set(group)

        if len(unique) == 1:
            final_labels.append(group[0])

        #O = outside, means that token is not a part of a named entity
        elif len(unique - {'O'}) == 1:
            final_labels.append(list(unique- {'O'})[0])

        else:
            final_labels.append('O')
    
    return final_labels
