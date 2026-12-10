// alert('hello team')

const toggleButton = document.getElementById('mobileicons');
const navLinks = document.getElementById('navitems');

toggleButton.addEventListener('click', () => {
    // navLinks.classList.add('show');
    // navLinks.classList.remove('show');
    navLinks.classList.toggle('show');
});

// Example starter JavaScript for disabling form submissions if there are invalid fields
(function () {
    'use strict'

    // Fetch all the forms we want to apply custom Bootstrap validation styles to
    var forms = document.querySelectorAll('.needs-validation')

    // Loop over them and prevent submission
    Array.prototype.slice.call(forms)
        .forEach(function (form) {
            form.addEventListener('submit', function (event) {
                if (!form.checkValidity()) {
                    event.preventDefault()
                    event.stopPropagation()
                }

                form.classList.add('was-validated')
            }, false)
        })
})()


// let myFromData = document.getElementById("myForm");
// myFromData.addEventListener("submit", (userData) => {
//     userData.preventDefault();

//     let userName = document.getElementById("clientname").value.trim();
//     let userMobile = document.getElementById("clientmobile").value.trim();
//     let userEmail = document.getElementById("clientemail").value.trim();
//     let userMessages = document.getElementById("cmessages").value.trim();

//     let isValid = true;
//     let Errname = document.getElementById("nameErr");
//     let Errmobile = document.getElementById("mobileErr")
//     let Erremail = document.getElementById("emailErr")
//     let Errmessage = document.getElementById("messagesErr")

//     if (!userName) {
//         Errname.textContent = "Please Fill the Name Data";
//         isValid = false
//     }
//     // else if (userName.length <= 10) {
//     //     Errname.textContent = "Please Fill the Correct Name Data";
//     //     isValid = false
//     // }

//     const mobilePattern = /[789][0-9]{9}/
//     if (!userMobile) {
//         Errmobile.textContent = "Please Fill the Mobile Data";
//         isValid = false;
//     }
//     else if (!(mobilePattern.test(userMobile))) {
//         Errmobile.textContent = "Please Fill the correct Mobile Data";
//         isValid = false;
//     }
//     else {
//         Errmobile.textContent = ""
//         isValid = true
//     }

//     const emailPattern = /[a-z0-9._%+\-]+@[a-z0-9.\-]+\.[a-z]/
//     if (!userEmail) {
//         Erremail.textContent = "Please Fill the email Data"
//         isValid = false
//     }
//     else if (!emailPattern.test(userEmail)) {
//         Erremail.textContent = "Please Fill the correct email Data"
//         isValid = false
//     }
//     else {
//         Erremail.textContent = ""
//         isValid = true
//     }

//     if (!userMessages) {
//         Errmessage.textContent = "Please Fill the Feedback Data"
//         isValid = false
//     }

//     if (isValid) {
//         const userInfo = {
//             userName,
//             userMobile,
//             userEmail,
//             userMessages
//         }
//         console.log(userInfo);
//         alert("Data saved in Console part ...!!")

//         myFromData.reset();
//     }

// })



