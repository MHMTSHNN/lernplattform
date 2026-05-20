import { Component, OnInit } from '@angular/core';
import { ActivatedRoute, RouterLink } from '@angular/router';
import { CommonModule } from '@angular/common';
import { QuizService } from '../../services/quiz.service';

@Component({
  selector: 'app-quiz',
  standalone: true,
  imports: [CommonModule, RouterLink],
  templateUrl: './quiz.component.html',
  styleUrl: './quiz.component.css'
})
export class QuizComponent implements OnInit {
  quiz: any = null;
  answers: {[questionId: number]: number} = {};
  result: any = null;
  loading = true;
  submitting = false;

  constructor(private route: ActivatedRoute, private quizService: QuizService) {}

  ngOnInit() {
    const id = Number(this.route.snapshot.paramMap.get('id'));
    this.quizService.getQuiz(id).subscribe({
      next: (data) => { this.quiz = data; this.loading = false; },
      error: () => { this.loading = false; }
    });
  }

  selectAnswer(questionId: number, choiceId: number) {
    this.answers[questionId] = choiceId;
  }

  isAnswered(questionId: number): boolean {
    return questionId in this.answers;
  }

  allAnswered(): boolean {
    return this.quiz?.questions?.every((q: any) => this.isAnswered(q.id));
  }

  submit() {
    this.submitting = true;
    const answers = Object.entries(this.answers).map(([q, c]) => ({ question: Number(q), choice: c }));
    this.quizService.submitQuiz(this.quiz.id, answers).subscribe({
      next: (res) => { this.result = res; this.submitting = false; },
      error: () => { this.submitting = false; }
    });
  }
}
