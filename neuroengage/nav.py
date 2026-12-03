"""One link bar, placed at the top of every page, so each page reaches all the others."""

PAGES = (
    ('index.html', 'Dashboard'),
    ('poster.html', 'Poster charts & maps'),
    ('map.html', 'Interactive map'),
    ('report.html', 'Progress report'),
    ('NeuroEngage_Progress_Report.pdf', 'Report PDF'),
    ('landscape.html', '20-year landscape'),
)


def site_nav(current, dark=True):
    """Pill links to every page except `current`. dark=True for a dark header band."""
    ink, line, hover = (('#FFFFFF', 'rgba(255,255,255,.35)', 'rgba(255,255,255,.14)') if dark
                        else ('#1C1B18', '#D9D6CC', '#F1EFE8'))
    links = ''.join(f'<a href="{href}">{label.replace("&", "&amp;")}</a>'
                    for href, label in PAGES if href != current)
    return (f'<style>.site-nav{{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px;}}'
            f'.site-nav a{{font-family:"DM Mono",monospace;font-size:11px;letter-spacing:.04em;color:{ink};'
            f'text-decoration:none;border:1px solid {line};border-radius:999px;padding:6px 12px;}}'
            f'.site-nav a:hover,.site-nav a:focus{{background:{hover};}}'
            f'@media print{{.site-nav{{display:none;}}}}</style>'
            f'<nav class="site-nav" aria-label="Other pages">{links}</nav>')
