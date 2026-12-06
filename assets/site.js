/* Tabs, copy buttons and the in-browser Python runner (Pyodide). */
(function () {
  // ---------- tabs
  document.querySelectorAll('.tabs').forEach(function (bar) {
    bar.addEventListener('click', function (e) {
      var b = e.target.closest('.tab'); if (!b) return;
      bar.querySelectorAll('.tab').forEach(function (t) {
        var on = t === b; t.classList.toggle('on', on); t.setAttribute('aria-selected', on);
        document.getElementById(t.dataset.pane).hidden = !on;
      });
    });
  });
  // ---------- copy
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.copy'); if (!b) return;
    var text = document.getElementById(b.dataset.for).value;
    var done = function () { var o = b.textContent; b.textContent = 'Copied'; setTimeout(function () { b.textContent = o; }, 1400); };
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(done);
    else { var t = document.createElement('textarea'); t.value = text; document.body.appendChild(t); t.select(); document.execCommand('copy'); t.remove(); done(); }
  });

  // ---------- runner
  var PYO = 'https://cdn.jsdelivr.net/pyodide/v0.28.3/full/';
  var pyPromise = null, loaded = {};
  function loadScript(src) {
    return new Promise(function (ok, bad) { var s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = function () { bad(new Error('Could not download Python. Check your internet connection.')); }; document.head.appendChild(s); });
  }
  function getPy() {
    if (!pyPromise) pyPromise = loadScript(PYO + 'pyodide.js').then(function () { return loadPyodide({ indexURL: PYO }); });
    return pyPromise;
  }
  var HARNESS = [
    'import sys, builtins, linecache, traceback, io, base64, os',
    '__figs = []',
    'def __show(*a, **k):',
    '    import matplotlib.pyplot as plt',
    '    for n in plt.get_fignums():',
    '        b = io.BytesIO(); plt.figure(n).savefig(b, format="png", dpi=100, bbox_inches="tight")',
    '        __figs.append(base64.b64encode(b.getvalue()).decode())',
    '    plt.close("all")',
    'def __input(prompt=""):',
    '    sys.stdout.write(str(prompt))',
    '    if not __stdin:',
    '        sys.stdout.write("\\n"); sys.stdout.flush()',
    '        raise EOFError("the program asked for more input than the Input box has. Add one value per line.")',
    '    v = __stdin.pop(0); sys.stdout.write(v + "\\n"); return v',
    'def __run(src, fname):',
    '    linecache.cache[fname] = (len(src), None, src.splitlines(True), fname)',
    '    if "matplotlib" in sys.modules or "matplotlib" in src or "seaborn" in src:',
    '        import matplotlib; matplotlib.use("AGG"); import matplotlib.pyplot as plt',
    '        plt.close("all"); plt.show = __show',
    '    builtins.input = __input',
    '    g = {"__name__": "__main__", "__file__": fname}',
    '    try:',
    '        exec(compile(src, fname, "exec"), g)',
    '        if "matplotlib.pyplot" in sys.modules:',
    '            import matplotlib.pyplot as plt',
    '            if plt.get_fignums(): __show()',
    '    except SystemExit:',
    '        pass',
    '    except BaseException as e:',
    '        sys.stdout.flush()',
    '        frames = [f for f in traceback.extract_tb(e.__traceback__) if f.filename == fname]',
    '        msg = "Traceback (most recent call last):\\n" + "".join(traceback.format_list(frames)) if frames else ""',
    '        sys.stderr.write(msg + "".join(traceback.format_exception_only(type(e), e)))',
    '    finally:',
    '        sys.stdout.flush(); sys.stderr.flush()',
  ].join('\n');

  document.querySelectorAll('.runner').forEach(function (box) {
    var ed = box.querySelector('.editor'), orig = box.querySelector('.orig');
    var inp = box.querySelector('.stdin'), inpOrig = box.querySelector('.stdin-orig');
    var out = box.querySelector('.out'), figs = box.querySelector('.figs'), status = box.querySelector('.status');
    var runBtn = box.querySelector('.run');
    box.querySelector('.reset').addEventListener('click', function () {
      ed.value = orig.value; if (inp) inp.value = inpOrig.value;
      out.hidden = true; out.textContent = ''; figs.innerHTML = ''; status.textContent = '';
    });
    runBtn.addEventListener('click', async function () {
      runBtn.disabled = true; out.hidden = true; out.textContent = ''; out.classList.remove('err'); figs.innerHTML = '';
      var t0 = Date.now(), src = ed.value, slug = box.dataset.slug, files = JSON.parse(box.dataset.files || '[]');
      try {
        status.textContent = pyPromise ? 'Starting…' : 'Downloading Python (first run only)…';
        var py = await getPy();
        status.textContent = 'Loading libraries…';
        await py.loadPackagesFromImports(src);
        if (/read_excel/.test(src) && !loaded.openpyxl) {
          status.textContent = 'Installing openpyxl…';
          await py.loadPackage('micropip');
          await py.runPythonAsync('import micropip\nawait micropip.install("openpyxl")'); loaded.openpyxl = 1;
        }
        if (/\bseaborn\b/.test(src) && !loaded.seaborn) {
          status.textContent = 'Installing Seaborn…';
          await py.loadPackage(['micropip', 'matplotlib', 'pandas']);
          await py.runPythonAsync('import micropip\nawait micropip.install("seaborn")'); loaded.seaborn = 1;
        }
        status.textContent = 'Preparing files…';
        var dir = '/home/pyodide/' + slug;
        if (!py.FS.analyzePath(dir).exists) py.FS.mkdirTree(dir);
        for (var i = 0; i < files.length; i++) {
          var r = await fetch(files[i].src); if (!r.ok) throw new Error('Could not load ' + files[i].name);
          py.FS.writeFile(dir + '/' + files[i].name, new Uint8Array(await r.arrayBuffer()));
        }
        py.FS.chdir(dir);
        var text = '', dec = new TextDecoder();
        var sink = { write: function (b) { text += dec.decode(b, { stream: true }); return b.length; } };
        py.setStdout(sink); py.setStderr(sink);
        if (!loaded.harness) { py.runPython(HARNESS); loaded.harness = 1; }
        var lines = inp ? inp.value.replace(/\r/g, '').split('\n') : [];
        while (lines.length && lines[lines.length - 1].trim() === '') lines.pop();
        py.globals.set('__stdin', py.toPy(lines));
        py.globals.get('__figs').clear();
        status.textContent = 'Running…';
        await py.runPythonAsync('__run(__src, __fname)', { globals: (function () { py.globals.set('__src', src); py.globals.set('__fname', box.dataset.main); return py.globals; })() });
        var imgs = py.globals.get('__figs').toJs();
        out.textContent = text || '(no printed output)'; out.hidden = false;
        if (/Traceback|Error:/.test(text) && /^\w*(Error|Exception)\b/m.test(text)) out.classList.add('err');
        imgs.forEach(function (b64) { var im = new Image(); im.src = 'data:image/png;base64,' + b64; im.alt = 'Chart drawn by the program'; figs.appendChild(im); });
        status.textContent = 'Finished in ' + ((Date.now() - t0) / 1000).toFixed(1) + ' s';
      } catch (err) {
        out.textContent = String(err && err.message || err); out.classList.add('err'); out.hidden = false;
        status.textContent = 'Stopped';
      } finally { runBtn.disabled = false; }
    });
  });
})();
