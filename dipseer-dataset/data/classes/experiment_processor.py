import os
from classes.data_processor import DataProcessor

class ExperimentProcessor:
    @staticmethod
    def process_experiments(base_path, group=None, experiment=None, subject=None):
        """
        Processes experiments. If group/experiment/subject are provided, only those
        will be processed (they must match folder names exactly).
        Returns a list containing all processed rows across processed subjects.
        """
        all_data = []

        # Determine which groups to process
        if group:
            groups = [group]
        else:
            groups = [d for d in os.listdir(base_path)
                      if os.path.isdir(os.path.join(base_path, d))]

        for grp in groups:
            group_path = os.path.join(base_path, grp)
            if not os.path.isdir(group_path):
                # provided group name might be wrong or it might not exist
                continue

            # Determine which experiments to process inside this group
            if experiment:
                experiments = [experiment]
            else:
                experiments = [d for d in os.listdir(group_path)
                               if os.path.isdir(os.path.join(group_path, d))]

            for exp in experiments:
                experiment_path = os.path.join(group_path, exp)
                if not os.path.isdir(experiment_path):
                    continue

                # Determine which subjects to process inside this experiment
                if subject:
                    subjects = [subject]
                else:
                    subjects = [d for d in os.listdir(experiment_path)
                                if os.path.isdir(os.path.join(experiment_path, d))]

                for sub in subjects:
                    subject_path = os.path.join(experiment_path, sub)
                    if not os.path.isdir(subject_path):
                        continue

                    # collect data for this single subject only
                    subject_data = []

                    for element in ["images", "labels", "watch_sensor"]:
                        subject_element_path = os.path.join(subject_path, element)
                        # preserve your original "__" exclusion if needed
                        if "__" in subject_element_path:
                            continue
                        if not os.path.exists(subject_element_path):
                            # element folder doesn't exist — skip
                            continue

                        subject_data.extend(DataProcessor.process_subject(subject_element_path))

                    # save one CSV per subject
                    filename = f"{grp}_{exp}_{sub}.csv"
                    DataProcessor.save_data_df(subject_data, filename)

                    # optionally keep a global list of everything processed
                    all_data.extend(subject_data)

        return all_data
