import pandas as pd
import os
import datetime

from classes.image_processor import ImageProcessor
from classes.label_reader import LabelReader
from classes.sensor_reader import SensorReader

class DataProcessor:
    @staticmethod
    def process_subject(subject_path):
        """
        subject_path may be the subject root or the images/ directory.
        This method will find images, labels, sensors correctly.
        """
        data = []

        image_paths = ImageProcessor.get_image_paths(subject_path)
        if not image_paths:
            return []

        labels = LabelReader.read_labels(subject_path)
        sensor_values = SensorReader.read_sensors(subject_path)

        subject, experiment = DataProcessor._extract_subject_experiment(subject_path)

        image_data = DataProcessor._process_images(image_paths, labels, subject, experiment)
        sensor_data = DataProcessor._process_sensors(sensor_values, subject, experiment)

        data.extend(image_data)
        data.extend(sensor_data)

        return data

    @staticmethod
    def _extract_subject_experiment(subject_path):
        subject = None
        experiment = None
        # Ensure we operate on the subject root (if an images/ path was passed, take parent)
        path = subject_path
        if os.path.basename(path) == "images":
            path = os.path.dirname(path)
        for part in path.replace("\\", "/").split("/"):
            if "experiment" in part:
                experiment = part
            elif "subject" in part:
                subject = part
        return subject, experiment

    @staticmethod
    def _process_images(image_paths, labels, subject, experiment):
        data = []
        for image_path in image_paths:
            image_time = DataProcessor._extract_image_time(image_path)
            metadata_path = ImageProcessor.get_metadata_path(image_path)
            # if metadata doesn't actually exist, set to empty string so CSV won't contain wrong paths
            if not os.path.exists(metadata_path):
                metadata_path = ""

            new_row = {
                "time": image_time,
                "subject": subject,
                "experiment": experiment,
                "image_path": image_path,
                "metadata": metadata_path,
            }
            new_row.update(DataProcessor._extract_labels_for_image(image_time, labels))
            data.append(new_row)
        return data

    @staticmethod
    def _extract_image_time(image_path):
        """
        Robust extraction of the time string from image filename.
        Expected filename examples:
          10_30_00_123.png  -> 10:30:00:123
          10_30_00.png      -> 10:30:00
        If filename has more underscores (e.g. subject prefix), we take the last 4 parts as time if possible.
        """
        name = os.path.splitext(os.path.basename(image_path))[0]
        parts = name.split("_")

        # If the filename contains a timestamp near the end (common), attempt to use last 4 parts.
        if len(parts) >= 4:
            time_parts = parts[-4:]
        else:
            time_parts = parts

        image_time = ":".join(time_parts)
        return image_time

    @staticmethod
    def _extract_labels_for_image(image_time, labels):
        label_data = {}
        for file_label, tags in labels.items():
            for tag in tags:
                # Some labelers may store 'datetime' or 'time' — handle both
                tag_time = tag.get("datetime") or tag.get("time")
                if tag_time == image_time:
                    base_label = file_label.replace(".json", "")
                    if "emotion" in tag:
                        label_data[f"{base_label} emotion"] = tag["emotion"]
                    if "attention" in tag:
                        label_data[f"{base_label} attention"] = tag["attention"]
                    break
            # ensure columns exist even if no tag matched (so CSV columns are consistent)
            base_label = file_label.replace(".json", "")
            if f"{base_label} emotion" not in label_data:
                label_data[f"{base_label} emotion"] = None
            if f"{base_label} attention" not in label_data:
                label_data[f"{base_label} attention"] = None
        return label_data

    @staticmethod
    def _process_sensors(sensor_values, subject, experiment):
        data = []
        for sensor_value in sensor_values:
            new_row = {
                "subject": subject,
                "experiment": experiment
            }
            for sensor, value in sensor_value.items():
                if sensor == "type_sensor":
                    continue
                elif sensor.lower() == "time":
                    new_row["time"] = value
                else:
                    type_sensor = sensor_value.get("type_sensor", "sensor")
                    new_row[f"{type_sensor} {sensor.lower()}"] = value
            data.append(new_row)
        return data

    @staticmethod
    def save_data_df(data, filename):
        if not data:
            print(f"No data to save for {filename}")
            return

        df = pd.DataFrame(data)

        # Safely parse times; skip rows without a time
        def parse_time(x):
            try:
                return datetime.datetime.strptime(x, '%H:%M:%S:%f').time()
            except Exception:
                try:
                    return datetime.datetime.strptime(x, '%H:%M:%S').time()
                except Exception:
                    return pd.NaT

        if 'time' in df.columns:
            df['time'] = df['time'].apply(parse_time)

        sort_cols = [c for c in ['experiment', 'subject', 'time'] if c in df.columns]
        if sort_cols:
            df_sorted = df.sort_values(by=sort_cols)
        else:
            df_sorted = df

        # Forward fill label columns (emotion/attention) where present
        for column in df_sorted.columns:
            if "emotion" in column or "attention" in column:
                df_sorted[column] = df_sorted[column].fillna(method='ffill')

        df_sorted.to_csv(filename, index=False)
        print(df_sorted)
