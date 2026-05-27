{
    'name': 'SmartMVJ Theme',
    'summary': 'SmartMVJ Theme - MVJ College of Engineering',
    'website' : 'https://openeducat.org/',
    'category': 'Theme',
    'version': '18.0.1.0',
    'author': 'MVJ College of Engineering',
    'depends': [
        'website',
        'theme_default',
    ],
    'data': [
        'views/homepage.xml',

    ],
    'assets': {
        'web._assets_primary_variables': [
            '/theme_web_openeducat/static/src/scss/primary_variables.scss',
        ],
        'web.assets_frontend': [
            '/theme_web_openeducat/static/src/scss/style.scss',
            '/theme_web_openeducat/static/src/js/home.js',
        ],
    },
    'images': [

        'static/description/theme_web_openeducat_cover.jpg',

        'static/description/theme_web_openeducat_screenshot.jpg',

    ],

    'license': 'LGPL-3',
    'application': True,
    'installable': True,
}
##############################################################################
