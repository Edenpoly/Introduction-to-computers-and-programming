"""Template for the text analysis script to be implemented in the Week 3 lab
and as homework. Copy or rename this file to 'text.py', i.e., drop the suffix
'_template' and add your team's information as string variables below.

This script is supposed to produce a text analysis comparing texts from
Jane Austin and Ernest Hemingway."""

student_id1 = '325755213'
student_email1 = 'eden.polyatsky2@gmail.com'

student_id2 = '324910660'
student_email2 = 'dianashutvin@gmail.com'

from lab3 import lower_case_word_list

a1_text = '"[Illustration: ·PRIDE AND PREJUDICE·... (גאווה ודעה קדומה)"'
a2_text = '"The family of Dashwood had long been settled in Sussex... (תבונה ורגישות)"'
h1_text = '"BOOK I... (וזרח השמש)"'
h2_text = '"MEN WITHOUT WOMEN... (גברים ללא נשים)"'

A1_WORDS = lower_case_word_list(A1_TEXT)
A2_WORDS = lower_case_word_list(A2_TEXT)
H1_WORDS = lower_case_word_list(H1_TEXT)
H2_WORDS = lower_case_word_list(H2_TEXT)

a1_list = [set(A1_WORDS)]
a2_list = [set(A2_WORDS)]
h1_list = [set(H1_WORDS)]
h2_list = [set(H2_WORDS)]

len_a1 = len(A1_SET)
len_a2 = len(A2_SET)
len_h1 = len(H1_SET)
len_h2 = len(H2_SET)

L_min = min(len_a1, len_a2, len_h1, len_h2)

min_length = 0

print(f'The minimal length among the four texts is {min_length}.')

print(f'Overall the four text samples use {None} unique words \
and {None} are common to all texts.')
print(f'The first 20 of those common words are {None}.')
print()

print(f'Hemingway uses on average a fraction of {None} unique words.')
print(f'Austin uses on average a fraction of {None} unique words.')
print()

print(f'A fraction of {None} of all unique words are common to both authors.')
print(f'A fraction of {None} are exclusively used by Austin')
print(f'A fraction of {None} are exclusively used by Hemmingway')
