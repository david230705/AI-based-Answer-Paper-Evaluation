from preprocessing.text_extraction import extract_text
from evaluation.evaluate import evaluate_answers
from scoring.score import generate_score
from preprocessing.student_segmenter import segment_student_answers
from ai_models.gemini_segmenter import segment_student_answers_with_gemini
from evaluation.semantic_alignment import split_answer_key
from utils.pdf_generator import generate_pdf_report

import io
import sys


def run_evaluation(answer_key_path, student_paper_path):
    buffer = io.StringIO()
    sys.stdout = buffer  # redirect prints

    answer_key_text = extract_text(answer_key_path, handwritten=False)
    raw_student_text = extract_text(student_paper_path, handwritten=True)

    student_text = "\n".join(segment_student_answers(raw_student_text))
    aligned = evaluate_answers(answer_key_text, student_text)
    score = generate_score(aligned)

    sys.stdout = sys.__stdout__  # restore

    log_text = buffer.getvalue()

    pdf_path = generate_pdf_report(score, aligned, log_text)

    return score, pdf_path


def run_evaluation_with_gemini(answer_key_path, student_paper_path):
    buffer = io.StringIO()
    sys.stdout = buffer

    answer_key_text = extract_text(answer_key_path, handwritten=False)
    raw_student_text = extract_text(student_paper_path, handwritten=True)

    key_answers = split_answer_key(answer_key_text)
    num_questions = len(key_answers)

    student_answers = segment_student_answers_with_gemini(
        raw_student_text,
        num_questions
    )

    student_text = "\n".join(student_answers)

    aligned = evaluate_answers(answer_key_text, student_text)
    score = generate_score(aligned)

    sys.stdout = sys.__stdout__

    log_text = buffer.getvalue()

    pdf_path = generate_pdf_report(score, aligned, log_text)

    return score, pdf_path