const form = document.getElementById('reportForm');
        form.addEventListener('submit', function(e) {
            e.preventDefault();

            const problem = document.getElementById('problem').value.trim();
            if (!problem) {
                alert("Please enter your problem.");
                return;
            }

            alert("Thank you for your submission!");

            form.reset();
        });
document.getElementById("exit").addEventListener("click",function(){
     window.location.href = "nextpage.html";
});