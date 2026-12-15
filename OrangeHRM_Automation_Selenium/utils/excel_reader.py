import openpyxl

class ExcelReader:

    @staticmethod
    def read_excel(file_path,sheet_name):
        workbook = openpyxl.load_workbook(file_path)
        try:
            sheet = workbook[sheet_name]
            rows = sheet.iter_rows(values_only=True)
            header_row = next(rows)
            test_rows = []
            for row in rows:
                row_dict = dict(zip(header_row, row))
                test_rows.append(row_dict)
        finally:
            workbook.close()

        return test_rows

