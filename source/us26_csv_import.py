# US26 (Sprint 2, 8 points) - Keya
# As a project manager, I want to import bugs from a CSV file with
# row-by-row validation and an error report so that I can migrate existing
# bug lists without corrupting data.


class CsvImporter:

    # Imports bugs from a CSV file. Returns the number of rows imported and
    # a list of error messages for the rows that were skipped.
    def import_bugs(self, acting_user, file_path):
        pass

    # Returns a list of error messages for one CSV row (empty if it's valid).
    def validate_row(self, row, row_number):
        pass
