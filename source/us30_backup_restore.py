# US30 (Sprint 2, 8 points) - Keya
# As an admin, I want to back up and restore the bug data file with an
# integrity check so that data can be recovered if the file is corrupted.


class BackupManager:

    # Copies the data file to a backup file along with a checksum.
    # Returns the backup file's name.
    def create_backup(self, acting_user, data_file):
        pass

    # Returns True if the backup's checksum still matches its contents.
    def verify_backup(self, backup_file):
        pass

    # Restores the data file from a backup. Refuses if the backup fails its
    # integrity check.
    def restore_backup(self, acting_user, backup_file, data_file):
        pass
