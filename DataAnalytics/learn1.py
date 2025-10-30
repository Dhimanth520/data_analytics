import PyPDF2 as p2
file = open('C:\\Users\\anura\\OneDrive\\Desktop\\DS\\DataAnalytics\\simple_2page.pdf', 'rb')
reader = p2.PdfReader(file)

x=reader.pages[0]
y=reader.pages[1]

print(x.extract_text())
print(y.extract_text())