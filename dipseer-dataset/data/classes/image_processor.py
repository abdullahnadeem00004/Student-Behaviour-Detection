import os

class ImageProcessor:
    @staticmethod
    def get_image_paths(image_dir):
        """
        Accepts either the full subject path or the images directory path.
        Returns sorted list of full image file paths if this is the images dir.
        """
        # If passed subject root, try its images subdirectory
        if os.path.isdir(image_dir) and os.path.basename(image_dir) != "images":
            candidate = os.path.join(image_dir, "images")
            if os.path.isdir(candidate):
                image_dir = candidate

        if os.path.isdir(image_dir) and os.path.basename(image_dir) == "images" and "general_cam_" not in image_dir:
            files = [f for f in os.listdir(image_dir)
                     if f.lower().endswith((".jpg", ".jpeg", ".png"))]
            files.sort()
            return [os.path.join(image_dir, file) for file in files]
        return []

    @staticmethod
    def get_metadata_path(image_path):
        """
        Returns full path to metadata json corresponding to image_path.
        Tries the subject/metadata folder first; if not found, walks up parents
        searching for a 'metadata' folder that contains the matching json.
        If nothing is found, returns the best guess path (subject/metadata/<image_stem>.json)
        so caller can check existence.
        """
        image_name = os.path.basename(image_path)
        image_stem = os.path.splitext(image_name)[0]
        metadata_filename = image_stem + ".json"

        # Start by checking the expected subject/metadata folder (images -> subject -> metadata)
        parent_dir = os.path.dirname(image_path)
        if os.path.basename(parent_dir) == "images":
            subject_root = os.path.dirname(parent_dir)
            metadata_candidate = os.path.join(subject_root, "metadata", metadata_filename)
            if os.path.exists(metadata_candidate):
                return metadata_candidate
            # if metadata folder exists but file missing, still return candidate so caller knows expected location
            if os.path.isdir(os.path.join(subject_root, "metadata")):
                return metadata_candidate

        # Fallback: walk upward from the image's directory searching for metadata/<image_stem>.json
        current = parent_dir
        while True:
            candidate = os.path.join(current, "metadata", metadata_filename)
            if os.path.exists(candidate):
                return candidate
            parent = os.path.dirname(current)
            if parent == current:
                break
            current = parent

        # Last resort: return a sensible path (sibling metadata folder under the nearest subject)
        # This gives a predictable path even if file doesn't exist (caller should check os.path.exists)
        # Try one level up (common layout) then just sibling metadata
        fallback = os.path.join(os.path.dirname(parent_dir), "metadata", metadata_filename)
        return fallback
