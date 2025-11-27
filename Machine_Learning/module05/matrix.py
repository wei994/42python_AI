class Matrix:
    def __init__(self, value):
        if isinstance(value, tuple):
            if len(value) != 2:
                raise ValueError(
                    "Shape must be a tuple of length 2:(rows, columns)")
            rows, cols = value
            if rows <= 0 or cols <= 0:
                raise ValueError("Shape values must be positive")

            self.data = [[0.0 for _ in range(cols)] for _ in range(rows)]
            self.shape = (rows, cols)
        elif isinstance(value, list):
            if not value or not isinstance(value[0], list):
                raise ValueError("Data must be a list of lists")

            row_length = len(value[0])
            for row in value:
                if not isinstance(row, list):
                    raise ValueError("Each row must be a list")
                if len(row) != row_length:
                    raise ValueError("All rows must have \
                                        the same number of column")

            self.data = value
            self.shape = (len(value), row_length)

        else:
            raise TypeError("Matrix must be initinalized with \
                                a list of lists or a shape tuple")

    def __add__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented

        if self.shape != other.shape:
            raise ValueError("Matrices must have same shape for addition")
        rows, cols = self.shape

        res = [[self.data[i][j] + other.data[i][j]
                for j in range(cols)] for i in range(rows)]
        return (res)

    def __repr__(self):
        return f"Matrix(shape={self.shape}, data={self.data})"
