import os
import json

class LabelReader:
    @staticmethod
    def read_labels(subject_path):
        """
        Accepts either the subject root or the images/labels path.
        Returns a dict mapping label filename -> parsed json content (as originally).
        """
        # If caller passed images/ or labels/ path, use its parent as subject root
        base = subject_path
        base_name = os.path.basename(subject_path)
        if base_name in ("images", "labels"):
            base = os.path.dirname(subject_path)

        label_path = os.path.join(base, "labels")
        labels = {}
        if os.path.isdir(label_path):
            for label_file in os.listdir(label_path):
                if label_file.endswith(".json"):
                    full = os.path.join(label_path, label_file)
                    try:
                        with open(full, 'r', encoding='utf-8') as file:
                            labels[label_file] = json.load(file)
                    except Exception:
                        # if a label file is malformed, skip it (could log)
                        continue
        return labels
