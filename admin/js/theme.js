// Sayfa açılır açılmaz titremeyi önlemek için temayı hemen uygula
(function() {
    var savedTheme = localStorage.getItem('hubrobotic_theme') || 'light';
    if (savedTheme === 'dark') {
        document.documentElement.classList.add('dark-mode');
        if (document.body) document.body.classList.add('dark-mode');
    }
})();

function applyTheme(theme) {
    if (theme === 'dark') {
        $('body').addClass('dark-mode');
        $('#themeIcon').removeClass('fa-moon-o').addClass('fa-sun-o text-warning');
        $('#themeText').text('Açık Mod');
    } else {
        $('body').removeClass('dark-mode');
        $('#themeIcon').removeClass('fa-sun-o text-warning').addClass('fa-moon-o');
        $('#themeText').text('Karanlık Mod');
    }
    localStorage.setItem('hubrobotic_theme', theme);
}

$(document).ready(function() {
    var savedTheme = localStorage.getItem('hubrobotic_theme') || 'light';
    applyTheme(savedTheme);

    $(document).on('click', '#themeToggleBtn', function() {
        var isDark = $('body').hasClass('dark-mode');
        applyTheme(isDark ? 'light' : 'dark');
    });
});