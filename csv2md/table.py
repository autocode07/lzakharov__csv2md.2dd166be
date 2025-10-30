import csv

from .utils import column_letter


class Table:
    def __init__(self, cells):
        self.cells = cells
        self.widths = self.__widths(cells)

    def markdown(self, center_aligned_columns=None, right_aligned_columns=None, no_header_row=False):
        if len(self.cells) == 0:
            return ''

        cells = [[cell.replace('|', r'\|') for cell in row] for row in self.cells]
        widths = self.__widths(cells)

        def ljust_row(row):
            return [cell.ljust(width) for cell, width in zip(row, widths)]

        def format_row(row):
            return '| ' + ' | '.join(row) + ' |'

        rows = [format_row(ljust_row(row)) for row in cells]
        separators = ['-' * width for width in widths]

        if right_aligned_columns is not None:
            for column in right_aligned_columns:
                separators[column] = ('-' * (widths[column] - 1)) + ':'
        if center_aligned_columns is not None:
            for column in center_aligned_columns:
                separators[column] = ':' + ('-' * (widths[column] - 2)) + ':'

        if no_header_row:
            width = len(cells[0])
            rows.insert(0, format_row(ljust_row(self.make_default_headers(width))))

        rows.insert(1, format_row(separators))

        return '\n'.join(rows)

    @staticmethod
    def __widths(cells):
        return list(map(max, zip(*[list(map(len, row)) for row in cells])))

    @staticmethod
    def parse_csv(file, delimiter=',', quotechar='"', columns=None):
        """TODO: Implement this function"""
        reader = csv.reader(file, delimiter=delimiter, quotechar=quotechar)
        rows = list(reader)
    
        if not rows:
            return Table([])
    
        if columns is not None:
            # Filter columns based on the columns parameter
            filtered_rows = []
            for row in rows:
                filtered_row = []
                for col_index in columns:
                    if col_index < len(row):
                        filtered_row.append(row[col_index])
                    else:
                        filtered_row.append('')
                filtered_rows.append(filtered_row)
            rows = filtered_rows
    
        return Table(rows)

    @staticmethod
    def make_default_headers(n):
        return tuple(map(column_letter, range(n)))
