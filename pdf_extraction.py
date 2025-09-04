import camelot

table = camelot.read_pdf('data.pdf')
print(table)

table.export('data.csv', f='csv',compress=True)
table[0].to_csv('data.csv')
