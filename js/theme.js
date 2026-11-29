(function () {
    'use strict';

    var storageKey = 'hubrobotic_theme';
    var darkMode = false;

    try {
        darkMode = window.localStorage.getItem(storageKey) === 'dark';
    } catch (error) {
        darkMode = false;
    }

    function refreshHeaderCartCount() {
        var counter = document.getElementById('cartHeaderCount');
        if (!counter) return;

        var count = 0;
        try {
            var cart = JSON.parse(window.localStorage.getItem('hubrobotic_cart') || '[]');
            if (Array.isArray(cart)) {
                count = cart.reduce(function (total, item) {
                    var quantity = parseInt(item && item.qty, 10);
                    return total + (Number.isFinite(quantity) && quantity > 0 ? quantity : 1);
                }, 0);
            }
        } catch (error) {
            count = 0;
        }
        counter.textContent = String(count);
    }

    function applyTheme(isDark) {
        darkMode = isDark;
        document.body.classList.toggle('dark-mode', isDark);
        document.dispatchEvent(new CustomEvent('hubrobotic:themechange', {
            detail: { theme: isDark ? 'dark' : 'light' }
        }));

        var button = document.getElementById('themeToggleBtn');
        if (!button) return;

        var icon = button.querySelector('.theme-toggle-icon');
        var label = button.querySelector('.theme-toggle-label');
        button.setAttribute('aria-pressed', String(isDark));
        button.setAttribute('aria-label', isDark ? 'Aydınlık moda geç' : 'Karanlık moda geç');
        button.title = isDark ? 'Aydınlık Moda Geç' : 'Karanlık Moda Geç';

        if (icon) {
            icon.className = 'fa theme-toggle-icon ' + (isDark ? 'fa-sun-o' : 'fa-moon-o');
        }
        if (label) {
            label.textContent = isDark ? 'Aydınlık Mod' : 'Karanlık Mod';
        }

        try {
            window.localStorage.setItem(storageKey, isDark ? 'dark' : 'light');
        } catch (error) {
            // Tema geçerli sayfa açıkken çalışmayı sürdürür; sadece tercih saklanamaz.
        }
    }

    function addThemeButton() {
        var button = document.getElementById('themeToggleBtn');
        if (!button) {
            var topBar = document.querySelector('.topmenu');
            if (!topBar) return;

            var list = topBar.querySelector('.top-data');
            if (list) {
                var item = document.createElement('li');
                item.className = 'theme-toggle-item';
                button = document.createElement('button');
                item.appendChild(button);
                list.appendChild(item);
            } else {
                var actions = topBar.querySelector('.container > div:last-child');
                if (!actions) return;
                button = document.createElement('button');
                button.className = 'theme-toggle-btn';
                actions.insertBefore(button, actions.firstChild);
            }

            button.id = 'themeToggleBtn';
            button.type = 'button';
            button.classList.add('theme-toggle-btn');
            button.innerHTML = '<i class="fa theme-toggle-icon mr-1" aria-hidden="true"></i><span class="theme-toggle-label"></span>';
        } else {
            var oldIcon = button.querySelector('#themeIcon');
            var oldLabel = button.querySelector('#themeText');
            if (oldIcon) oldIcon.className = 'fa theme-toggle-icon mr-1';
            if (oldLabel) oldLabel.className = 'theme-toggle-label';
        }

        button.addEventListener('click', function () {
            applyTheme(!darkMode);
        });
        applyTheme(darkMode);
    }

    function start() {
        addThemeButton();
        refreshHeaderCartCount();
    }

    window.addEventListener('storage', function (event) {
        if (event.key === 'hubrobotic_cart') refreshHeaderCartCount();
    });

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', start);
    } else {
        start();
    }
}());
