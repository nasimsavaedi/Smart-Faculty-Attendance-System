// مدیریت هوشمند تم در صفحه لاگین با حافظه مرورگر
const themeToggle = document.getElementById('theme-toggle');
const themeIcon = document.getElementById('theme-icon');
const body = document.body;

if (themeToggle) {
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'light') {
        body.classList.remove('dark-mode');
        themeIcon.className = 'fas fa-moon';
    } else {
        body.classList.add('dark-mode');
        themeIcon.className = 'fas fa-sun';
    }

    themeToggle.addEventListener('click', () => {
        body.classList.toggle('dark-mode');
        if (body.classList.contains('dark-mode')) {
            themeIcon.className = 'fas fa-sun';
            localStorage.setItem('theme', 'dark');
        } else {
            themeIcon.className = 'fas fa-moon';
            localStorage.setItem('theme', 'light');
        }
    });
}

// وضعیت فعلی فرم (login یا signup)
let isLoginMode = true;

function toggleAuthMode(event) {
    event.preventDefault();
    isLoginMode = !isLoginMode;

    const formTitle = document.getElementById('formTitle');
    const formSubtitle = document.getElementById('formSubtitle');
    const submitBtn = document.getElementById('submitBtn');
    const toggleText = document.getElementById('toggleText');
    const signupFields = document.querySelectorAll('.signup-field');
    const loginFields = document.querySelectorAll('.login-field');
    const roleSelect = document.getElementById('userRole');

    if (!isLoginMode) {
        // تغییر به حالت ثبت‌نام
        formTitle.innerText = "ثبت‌نام اساتید جدید";
        formSubtitle.innerText = "لطفاً اطلاعات خود را جهت احراز هویت وارد کنید";
        submitBtn.innerText = "تکمیل ثبت‌نام و عضویت";
        toggleText.innerHTML = 'قبلاً ثبت‌نام کرده‌اید؟ <a href="#" onclick="toggleAuthMode(event)">ورود به سامانه</a>';
        
        signupFields.forEach(field => field.style.display = 'block');
        loginFields.forEach(field => field.style.display = 'none');
        
        // در حالت ثبت‌نام فیلدهای جدید اجباری می‌شوند و نقش غیراجباری می‌شود
        document.getElementById('fullName').required = true;
        document.getElementById('universityEmail').required = true;
        roleSelect.required = false;
    } else {
        // تغییر به حالت ورود
        formTitle.innerText = "سامانه حضور و غیاب اساتید";
        formSubtitle.innerText = "لطفاً اطلاعات ورود خود را وارد کنید";
        submitBtn.innerText = "ورود به پنل کاربری";
        toggleText.innerHTML = 'استاد جدید هستید؟ <a href="#" onclick="toggleAuthMode(event)">ثبت‌نام در سامانه</a>';
        
        signupFields.forEach(field => field.style.display = 'none');
        loginFields.forEach(field => field.style.display = 'block');
        
        document.getElementById('fullName').required = false;
        document.getElementById('universityEmail').required = false;
        roleSelect.required = true;
    }
}

// تابع مدیریت کلیک روی دکمه اصلی (ورود یا ثبت‌نام)
function handleAuth(event) {
    event.preventDefault();

    const nationalId = document.getElementById('nationalId').value;
    const password = document.getElementById('password').value;

    if (isLoginMode) {
        // منطق ورود
        const role = document.getElementById('userRole').value;
        console.log("ورود کاربر:", nationalId, "با نقش:", role);
        alert('خوش آمدید! در حال انتقال به داشبورد سامانه...');
        window.location.href = `dashboard.html?role=${role}`;
    } else {
        // منطق ثبت‌نام
        const fullName = document.getElementById('fullName').value;
        const email = document.getElementById('universityEmail').value;
        
        console.log("ثبت نام جدید:", fullName, nationalId, email);
        
        // یک پیغام موفقیت‌آمیز شیک
        alert(`ثبت‌نام شما با موفقیت انجام شد استاد ${fullName}!\nحساب شما احراز هویت شد. حالا می‌توانید وارد شوید.`);
        
        // بازگرداندن فرم به حالت ورود برای اینکه استاد لاگین کند
        toggleAuthMode(event);
    }
}