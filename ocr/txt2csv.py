import PyPDF2
import csv

OUTPUT_FILE = 'ocr.csv'
INPUT_FILE = 'ocr.txt'

def txt2csv(txt_path, csv_path):
    # Open the PDF file
    with open(txt_path, 'rb') as pdf_file:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        
        # Open the CSV file for writing
        with open(csv_path, 'w', newline='') as csv_file:
            csv_writer = csv.writer(csv_file)
            
            # Iterate through each page in the PDF
            for page in pdf_reader.pages:
                # Extract text from the page
                text = page.extract_text()
                
                # Split the text into lines
                lines = text.split('\n')
                
                # Write each line to the CSV file
                for line in lines:
                    csv_writer.writerow([line])


# Open file 
with open(INPUT_FILE) as f: 
    reader_obj = csv.reader(f) 
    output_rows = []
    
    topic, chapter, questionNbr, questionText, questionType, answer1, answer2, answer3, answer4, answer5, answer6, correctresponse, explanation = '','', '', '', '', '', '', '', '', '', '', '',''
    questionType = 'multiple choice'
    correctresponse = 'TBD'
    questionSectionHeaderLineNbr = None
    questionCurrentSection = None
    for row in reader_obj: 
        line = ",".join([str(item) for item in row])
        # print(line)
        lineRecognized = False
        lineNum = reader_obj.line_num
        if ((line.startswith('Question:'))  or 
           (line.startswith('a)'))  or 
           (line.startswith('b)'))  or 
           (line.startswith('c)'))  or 
           (line.startswith('d)'))  or 
           (line.startswith('e)'))  or 
           (line.startswith('Topic:'))  or 
           (line.startswith('Explanation:'))  or 
           (line.startswith('Chapter:')) or
           (line=="")
           )  :
                lineRecognized = True
        if (line.startswith('Question:'))  : 
            # Write previous row to output
            if (questionText != '' and not questionText.startswith('???')):
                output_rows.append([questionText, questionType, answer1, answer2, answer3, answer4, answer5, answer6, correctresponse, topic, chapter, explanation])

            questionCurrentSection = 1
            questionText = line[10:]
            questionSectionHeaderLineNbr = lineNum 
                    
        if (line.startswith('a)'))                                : 
            questionCurrentSection = 2
            answer1 = line[3:]
            questionSectionHeaderLineNbr = lineNum 
               
        if (line.startswith('b)'))                                : 
            questionCurrentSection = 3
            answer2 = line[3:]
            questionSectionHeaderLineNbr = lineNum 
        
        if (line.startswith('c)'))                                : 
            questionCurrentSection = 4
            answer3 = line[3:]

            questionSectionHeaderLineNbr = lineNum 
 
        if (line.startswith('d)'))                                : 
            questionCurrentSection = 5
            answer4 = line[3:]
            questionSectionHeaderLineNbr = lineNum 
 
        if (line.startswith('e)'))                                : 
            questionCurrentSection = 6
            answer5 = line[3:]

            questionSectionHeaderLineNbr = lineNum 

        if (line.startswith('Topic:'))                                : 
            questionCurrentSection = 7
            topic = line[7:]
            questionSectionHeaderLineNbr = lineNum 
                            
        if (line.startswith('Chapter:'))                                : 
            questionCurrentSection = 8
            chapter = line[9:]

            questionSectionHeaderLineNbr = lineNum 
        if (line.startswith('Explanation:'))                                : 
            questionCurrentSection = 9
            explanation = line[13:]
            questionSectionHeaderLineNbr = lineNum                    
                     
            
        if not(lineRecognized)  :
            print(f"LINE NOT RECOGNIZED: {lineNum}")# \n row: {row} \n   \n questionText: {questionText} \n questionType: {questionType} \n answer1: {answer1} \n answer2: {answer2} \n answer3: {answer3} \n answer4: {answer4} \n answer5: {answer5} \n answer6: {answer6} \n correctresponse: {correctresponse} \n topic: {topic} \n chapter: {chapter} \n explanation: {explanation} \n")
    with open(OUTPUT_FILE, 'w', newline='') as f:
        writer = csv.writer(f , quoting=csv.QUOTE_STRINGS)
        writer.writerows(output_rows)            
        
        

