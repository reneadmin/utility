import PyPDF2
import csv

def pdf_to_csv(pdf_path, csv_path):
    # Open the PDF file
    with open(pdf_path, 'rb') as pdf_file:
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

# Usage example
#pdf_to_csv('input.pdf', 'output.csv')


# Python program to read CSV file line by line 
# import necessary packages 

# Open file 
with open('dmbok2-exam.csv') as f: 
    reader_obj = csv.reader(f) 
    output_rows = []
    
    chapter, questionNbr, questionText, questionType, answer1, answer2, answer3, answer4, answer5, answer6, correctresponse, explanation = '', '', '', '', '', '', '', '', '', '', '',''
    questionSectionHeaderLineNbr = None
    questionCurrentSection = None
    for row in reader_obj: 
        line = ",".join([str(item) for item in row])
        # print(line)
        lineNum = reader_obj.line_num
 
        if (line.startswith('Chapter'))                                 : 
            chapterNew = line
            questionCurrentSection = 0
            questionSectionHeaderLineNbr = lineNum 
        
        if (line.startswith('Question') and  line[-1].isdigit() )  : 
            questionCurrentSection = 1
            questionSectionHeaderLineNbr = lineNum 
            
        if (line.startswith('Question') and line.endswith('Type'))      : 
            questionCurrentSection = 2
            questionSectionHeaderLineNbr = lineNum 
        
        if (line.startswith('Answer 1'))                                : 
            questionCurrentSection = 3
            questionSectionHeaderLineNbr = lineNum 
        
        if (line.startswith('Answer 2'))                                : 
            questionCurrentSection = 4
            questionSectionHeaderLineNbr = lineNum 
        
        if (line.startswith('Answer 3'))                                : 
            questionCurrentSection = 5
            questionSectionHeaderLineNbr = lineNum 
        
        if (line.startswith('Answer 4'))                                : 
            questionCurrentSection = 6
            questionSectionHeaderLineNbr = lineNum 
        if (line.startswith('Answer 5'))                                : 
            questionCurrentSection = 7
            questionSectionHeaderLineNbr = lineNum 
        if (line.startswith('Answer 6'))                                : 
            questionCurrentSection = 8
            questionSectionHeaderLineNbr = lineNum 
        if (line.startswith('Correct Response'))                        : 
            questionCurrentSection = 9
            questionSectionHeaderLineNbr = lineNum 
        if (line.startswith('Explanation'))                             : 
            questionCurrentSection = 10
            questionSectionHeaderLineNbr = lineNum 

        
        
        #print('************** New Chapter **************')
        if (questionCurrentSection==0):
            if (questionSectionHeaderLineNbr == lineNum):
                chapterNew = line
            else:
                chapterNew += line
                            
        #print('************** New Question **************')
        if (questionCurrentSection==1 ):
            if (questionSectionHeaderLineNbr == lineNum):
                # First output row with last known chapter value. Then assign chapter to chapterNew
                
                output_rows.append([chapter, questionNbr, questionText, questionType, answer1, answer2, answer3, answer4, answer5, answer6, correctresponse, explanation])
                chapter = chapterNew
                questionNbr, questionText, questionType, answer1, answer2, answer3, answer4, answer5, answer6, correctresponse, explanation = '', '', '', '', '', '', '', '', '', '', ''
                questionNbr=line                
            else:
                questionText+= f"{line} "  

        #print('************** New questionType **************')
        if (questionCurrentSection==2):
            if (questionSectionHeaderLineNbr == lineNum):
 
                questionType, answer1, answer2, answer3, answer4, answer5, answer6, correctresponse, explanation = '', '', '', '', '', '', '', '', ''
            else:
                questionType+= f"{line} "
                              
        #print('************** New Answer1 **************')
        if (questionCurrentSection==3):
            if (questionSectionHeaderLineNbr == lineNum):
 
                answer1, answer2, answer3, answer4, answer5, answer6, correctresponse, explanation = '', '', '', '', '', '', '', ''
            else:
                answer1+= f"{line} "
                            
            
       #print('************** New Answer2 **************')
        if (questionCurrentSection==4):
            if (questionSectionHeaderLineNbr == lineNum):
 
                answer2, answer3, answer4, answer5, answer6, correctresponse, explanation = '', '', '', '', '', '', ''
            else:
                answer2+= f"{line} "                     
           
       #print('************** New Answer3 **************')
        if (questionCurrentSection==5):
            if (questionSectionHeaderLineNbr == lineNum):
 
                answer3, answer4, answer5, answer6, correctresponse, explanation = '', '', '', '', '', ''
            else:
                answer3+= f"{line} "
                            
      
       #print('************** New Answer4 **************')
        if (questionCurrentSection==6):
            if (questionSectionHeaderLineNbr == lineNum):
 
                answer4, answer5, answer6, correctresponse, explanation = '', '', '', '', ''
            else:
                answer4+= f"{line} "
                            
      
       #print('************** New Answer5 **************')
        if (questionCurrentSection==7):
            if (questionSectionHeaderLineNbr == lineNum):
 
                answer5, answer6, correctresponse, explanation = '', '', '', ''
            else:
                answer5+= f"{line} "
                            
        #print('************** New Answer6 **************')
        if (questionCurrentSection==8):
            if (questionSectionHeaderLineNbr == lineNum):
 
                answer6, correctresponse, explanation = '', '', ''
            else:
                answer6+= f"{line} "
                             
        #print('************** New Correct Response **************')
        if (questionCurrentSection==9):
            if (questionSectionHeaderLineNbr == lineNum):
 
                correctresponse,explanation = '',''
            else:
                correctresponse+= line
                            
       #print('************** New Explanation **************')
        if (questionCurrentSection==10):
            if (questionSectionHeaderLineNbr == lineNum):
 
                explanation = ''
            else:
                explanation+= f"{line} "
                            
                     
            
        # if (questionNbr == "Question 6") & (questionCurrentSection==9) & (chapter == "Chapter 1") :
        #     print(f"row: {row} \n chapter: {chapter} \n  questionNbr: {questionNbr} \n questionText: {questionText} \n questionType: {questionType} \n answer1: {answer1} \n answer2: {answer2} \n answer3: {answer3} \n answer4: {answer4} \n answer5: {answer5} \n answer6: {answer6} \n correctresponse: {correctresponse} \n explanation: {explanation} \n")
with open('output.csv', 'w', newline='') as f:
    writer = csv.writer(f , quoting=csv.QUOTE_STRINGS)
    writer.writerows(output_rows)            
        
        

