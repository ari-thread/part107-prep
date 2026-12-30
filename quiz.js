/* Interactive check for practice questions on study pages. Works without it: every question has a "Show answer" section. */
(function () {
  "use strict";
  var quizzes = document.querySelectorAll(".quiz");
  if (!quizzes.length) return;
  quizzes.forEach(function (quiz) {
    var questions = quiz.querySelectorAll(".practice-q[data-answer]");
    var score = quiz.querySelector(".quiz-score");
    var answered = {};
    function update() {
      if (!score) return;
      var ids = Object.keys(answered);
      var right = ids.filter(function (k) { return answered[k]; }).length;
      score.textContent = ids.length ? "Checked " + ids.length + " of " + questions.length + " · correct on first try: " + right : "";
    }
    questions.forEach(function (q, qi) {
      var answer = parseInt(q.getAttribute("data-answer"), 10);
      var feedback = q.querySelector(".quiz-feedback");
      q.addEventListener("change", function (e) {
        if (!e.target || e.target.type !== "radio") return;
        var picked = parseInt(e.target.value, 10);
        var correct = picked === answer;
        if (!(qi in answered)) answered[qi] = correct;
        var letter = "ABCD".charAt(answer);
        feedback.textContent = correct ? "Correct." : "Not quite. The answer is " + letter + ". Open “Show answer” for the explanation.";
        feedback.className = "quiz-feedback " + (correct ? "is-correct" : "is-wrong");
        update();
      });
    });
  });
})();
