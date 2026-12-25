from pathlib import Path
import sys

root = Path.cwd()
jsx = root / 'src' / 'main.jsx'
css = root / 'src' / 'style.css'
if not jsx.is_file() or not css.is_file():
    sys.exit('Run this from the portfolio folder containing src/main.jsx and src/style.css.')
text = jsx.read_text(encoding='utf-8')
styles = css.read_text(encoding='utf-8')
start = text.find('function NetworkArt()')
end = text.find('function Project(', start)
if start < 0 or end < 0:
    sys.exit('Could not find the expected graphic in src/main.jsx. No files were changed.')
art = '''function NetworkArt(){return <div className="network-art signal-art" aria-hidden="true"><div className="signal-top"><span>✳ &nbsp; BUILDING WITH INTENTION</span><span>01 / 03</span></div><div className="signal-window"><div className="signal-window-head"><span className="signal-dots"><i/><i/><i/></span><span>idea_to_impact.py</span><span>↗</span></div><div className="signal-code"><div><b>01</b><span><em>from</em> curiosity <em>import</em> ideas</span></div><div><b>02</b><span><em>from</em> engineering <em>import</em> craft</span></div><div><b>03</b><span>&nbsp;</span></div><div><b>04</b><span><em>def</em> <strong>build</strong>(idea):</span></div><div><b>05</b><span>&nbsp;&nbsp;explore(idea)</span></div><div><b>06</b><span>&nbsp;&nbsp;experiment()</span></div><div><b>07</b><span>&nbsp;&nbsp;<em>return</em> something_useful<span className="signal-cursor">_</span></span></div></div></div><div className="signal-bottom"><span>THOUGHTFUL AI<br/>MADE PRACTICAL</span><span>AI / ML<br/>ENGINEERING</span></div></div>}\n'''
text = text[:start] + art + text[end:]
anchor = '<a className="contact-mail" href="mailto:iamksv2003@gmail.com">iamksv2003@gmail.com <ArrowUpRight size={22}/></a>'
phone = '<a className="contact-phone" href="tel:+918240550680">+91 82405 50680 <ArrowUpRight size={18}/></a>'
if phone not in text:
    if anchor not in text:
        sys.exit('Could not find the expected contact email. No files were changed.')
    text = text.replace(anchor, anchor + phone, 1)
marker = '/* portfolio hero and phone update */'
if marker not in styles:
    styles += '''\n/* portfolio hero and phone update */
.signal-art{display:flex;flex-direction:column;justify-content:space-between;padding:7%;background:radial-gradient(circle at 50% 45%,#28402a 0,#172119 43%,#111714 85%)}
.signal-top,.signal-bottom{position:relative;z-index:2;display:flex;justify-content:space-between;gap:12px;color:#a6b7a4;font-size:9px;font-weight:700;letter-spacing:.14em;line-height:1.7}
.signal-top span:last-child{color:#b9f475}.signal-bottom span:last-child{text-align:right}
.signal-window{position:relative;z-index:2;width:90%;align-self:center;background:#0d1410;border:1px solid #394c3b;border-radius:8px;box-shadow:0 24px 55px #0008;overflow:hidden;transform:rotate(-3deg)}
.signal-window-head{height:42px;display:flex;align-items:center;justify-content:space-between;gap:10px;padding:0 16px;border-bottom:1px solid #293b2c;color:#8b9d89;font:10px monospace}.signal-dots{display:flex;gap:5px}.signal-dots i{width:7px;height:7px;border-radius:50%;background:#69845f}.signal-dots i:first-child{background:#b9f475}
.signal-code{padding:clamp(16px,4vw,30px) 15px;font:clamp(9px,1.2vw,13px)/2.3 monospace;color:#c8d3c4;white-space:nowrap}.signal-code div{display:flex;gap:clamp(9px,2vw,23px)}.signal-code b{color:#506552;font-weight:400}.signal-code em{font-style:normal;color:#b9f475}.signal-code strong{color:#e4f5d5;font-weight:500}.signal-cursor{color:#b9f475}
.contact-phone{display:flex;align-items:center;gap:14px;width:max-content;margin-top:16px;padding-bottom:7px;border-bottom:1px solid #507342;font:600 18px 'Space Grotesk',sans-serif}.contact-phone:hover{color:#4b723c}
@media(max-width:520px){.signal-code{font-size:clamp(8px,2.7vw,12px)}.contact-phone{font-size:15px}}
'''
jsx.write_text(text, encoding='utf-8')
css.write_text(styles, encoding='utf-8')
print('Updated src/main.jsx and src/style.css.')
