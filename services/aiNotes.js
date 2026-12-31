/* TierOne Study Notes AI Service (Google Gemini API)
 * Isolated helper for Study Notes AI actions:
 *   - Check for Gaps ('gaps')
 *   - Clean & Format Notes ('format')
 *   - Quiz Me on My Notes ('quiz')
 *
 * Key resolution order (never hardcodes API keys):
 *   1. User BYOK key saved in browser localStorage ('l1-academy-notes-gemini-key')
 *   2. Gemini key saved in TierOne AI Mock Coach ('l1-academy-ai-config')
 *   3. Optional local dev runtime hook (window.__TIERONE_ENV__?.VITE_GEMINI_API_KEY)
 */
(function (global) {
  'use strict';

  const DEFAULT_MODEL = 'gemini-4-hydrogen';
  const MODEL_FALLBACK_CHAIN = ['gemini-4-hydrogen', 'gemini-3.8-flash', 'gemini-3.5-flash-lite'];
  const NOTES_KEY_STORAGE = 'l1-academy-notes-gemini-key';
  const NOTES_MODEL_STORAGE = 'l1-academy-notes-gemini-model';
  const ENDPOINT_BASE = 'https://generativelanguage.googleapis.com/v1beta/models';
  const FORMAT_CHUNK_CHAR_LIMIT = 4500;
  const REQUEST_TIMEOUT_MS = 35000;

  function getModelPreference() {
    try {
      const saved = (localStorage.getItem(NOTES_MODEL_STORAGE) || '').trim();
      if (saved === 'auto' || MODEL_FALLBACK_CHAIN.includes(saved)) return saved;
    } catch {}
    return 'auto';
  }

  function saveModelPreference(pref) {
    const clean = String(pref || '').trim();
    const valid = clean === 'auto' || MODEL_FALLBACK_CHAIN.includes(clean) ? clean : 'auto';
    try {
      if (valid === 'auto') localStorage.removeItem(NOTES_MODEL_STORAGE);
      else localStorage.setItem(NOTES_MODEL_STORAGE, valid);
    } catch {}
    return valid;
  }

  function resolveModelChain(preferred) {
    const pref = (preferred && (preferred === 'auto' || MODEL_FALLBACK_CHAIN.includes(preferred)))
      ? preferred
      : getModelPreference();
    if (pref === 'auto') return [...MODEL_FALLBACK_CHAIN];
    return [pref, ...MODEL_FALLBACK_CHAIN.filter(m => m !== pref)];
  }

  function getPreferredModelLabel() {
    const pref = getModelPreference();
    return pref === 'auto' ? `${DEFAULT_MODEL} (auto)` : pref;
  }

  function getEnvViteKey() {
    try {
      if (global.__TIERONE_ENV__ && typeof global.__TIERONE_ENV__.VITE_GEMINI_API_KEY === 'string') {
        return global.__TIERONE_ENV__.VITE_GEMINI_API_KEY.trim();
      }
    } catch {}
    return '';
  }

  function getGeminiApiKey(fallbackCfg) {
    try {
      const own = localStorage.getItem(NOTES_KEY_STORAGE);
      if (own && own.trim()) return own.trim();
    } catch {}
    if (fallbackCfg && fallbackCfg.provider === 'gemini' && typeof fallbackCfg.apiKey === 'string' && fallbackCfg.apiKey.trim()) {
      return fallbackCfg.apiKey.trim();
    }
    return getEnvViteKey();
  }

  function hasDedicatedNotesKey() {
    try {
      return Boolean((localStorage.getItem(NOTES_KEY_STORAGE) || '').trim());
    } catch {
      return false;
    }
  }

  function saveGeminiApiKey(key) {
    const clean = String(key || '').trim();
    try {
      if (clean) localStorage.setItem(NOTES_KEY_STORAGE, clean);
      else localStorage.removeItem(NOTES_KEY_STORAGE);
    } catch {}
    return clean;
  }

  function clearGeminiApiKey() {
    try {
      localStorage.removeItem(NOTES_KEY_STORAGE);
    } catch {}
  }

  function escHtml(s) {
    return String(s ?? '').replace(/[&<>"']/g, c => ({
      '&': '&amp;',
      '<': '&lt;',
      '>': '&gt;',
      '"': '&quot;',
      "'": '&#39;'
    }[c]));
  }

  function defaultSanitizeUrl(raw, allowDataImg) {
    const val = String(raw || '').trim();
    if (!val) return '';
    if (allowDataImg && /^data:image\/(png|jpeg|jpg|webp|gif);base64,[a-z0-9+/=]+$/i.test(val)) return val;
    let candidate = val;
    if (!/^[a-z][a-z0-9+.-]*:/i.test(candidate)) {
      if (candidate.startsWith('//')) candidate = 'https:' + candidate;
      else if (candidate.includes('.') && !/\s/.test(candidate)) candidate = 'https://' + candidate;
    }
    try {
      const u = new URL(candidate);
      if (['http:', 'https:', 'mailto:'].includes(u.protocol)) return u.href;
    } catch {}
    return '';
  }

  function readPrePlainText(preNode) {
    if (!preNode) return '';
    const clone = preNode.cloneNode(true);
    clone.querySelectorAll('br').forEach(br => br.replaceWith('\n'));
    clone.querySelectorAll('div,p,li').forEach(el => {
      if (el.previousSibling) el.before('\n');
    });
    return clone.textContent.replace(/\u200B/g, '').trim();
  }

  function extractNotesWithImageTokens(rootEl, sanitizeUrlFn) {
    const sanitizeUrl = typeof sanitizeUrlFn === 'function' ? sanitizeUrlFn : defaultSanitizeUrl;
    const images = [];
    const highlights = [];
    if (!rootEl) return { markdown: '', images, highlights };

    const walk = (node, listDepth = 0) => {
      if (!node) return '';
      if (node.nodeType === 3) return node.textContent;
      if (node.nodeType !== 1) return '';
      const tag = node.tagName.toUpperCase();
      if (tag === 'IMG') {
        const src = sanitizeUrl(node.getAttribute('src'), true);
        if (!src) return '';
        const alt = (node.getAttribute('alt') || 'Note image').slice(0, 120);
        const idx = images.length + 1;
        const token = `[[IMAGE_${idx}]]`;
        images.push({ index: idx, token, src, alt });
        return `\n${token}\n`;
      }
      if (tag === 'BR') return '\n';
      if (tag === 'HR') return '\n---\n';
      if (tag === 'INPUT') return '';
      if (tag === 'LABEL' && node.classList && node.classList.contains('note-task')) {
        const cb = node.querySelector('input[type="checkbox"]');
        const txt = Array.from(node.childNodes).map(c => walk(c, listDepth)).join('').trim();
        return txt ? `- [${cb && cb.checked ? 'x' : ' '}] ${txt}\n` : '';
      }
      if (tag === 'UL' || tag === 'OL') {
        const listInner = Array.from(node.childNodes)
          .filter(c => !(c.nodeType === 3 && !c.textContent.trim()))
          .map(c => walk(c, listDepth + 1))
          .join('');
        return `\n${listInner.replace(/\n+$/g, '')}\n`;
      }
      const nextDepth = listDepth;
      const inner = Array.from(node.childNodes).map(c => walk(c, nextDepth)).join('');
      if (tag === 'H1') return `\n# ${inner.trim()}\n`;
      if (tag === 'H2') return `\n## ${inner.trim()}\n`;
      if (tag === 'H3') return `\n### ${inner.trim()}\n`;
      if (tag === 'H4') return `\n#### ${inner.trim()}\n`;
      if (tag === 'H5') return `\n##### ${inner.trim()}\n`;
      if (tag === 'H6') return `\n###### ${inner.trim()}\n`;
      if (tag === 'BLOCKQUOTE') {
        const qTxt = inner.trim().split('\n').map(l => `> ${l.trim()}`).join('\n');
        return `\n${qTxt}\n`;
      }
      if (tag === 'PRE') {
        const codeTxt = readPrePlainText(node);
        return codeTxt ? `\n\`\`\`\n${codeTxt}\n\`\`\`\n` : '';
      }
      if (tag === 'CODE') return inner.trim() ? `\`${inner.trim()}\`` : '';
      if (tag === 'B' || tag === 'STRONG') return inner.trim() ? `**${inner.trim()}**` : '';
      if (tag === 'I' || tag === 'EM') return inner.trim() ? `*${inner.trim()}*` : '';
      if (tag === 'S' || tag === 'STRIKE') return inner.trim() ? `~~${inner.trim()}~~` : '';
      if (tag === 'MARK') {
        const cleanHl = inner.trim();
        if (!cleanHl) return '';
        if (node.classList && node.classList.contains('nt-hl-warn')) {
          return `==!${cleanHl}!==`;
        }
        if (node.classList && node.classList.contains('nt-hl-tip')) {
          return `==+${cleanHl}+==`;
        }
        if (node.style && node.style.backgroundColor) {
          highlights.push({ text: cleanHl.toLowerCase(), bg: node.style.backgroundColor });
        }
        return `==${cleanHl}==`;
      }
      if (tag === 'U') {
        const cleanU = inner.trim();
        return cleanU ? `__${cleanU}__` : '';
      }
      if (tag === 'A') {
        const href = node.getAttribute('href') || '';
        return href ? `[${inner.trim() || href}](${href})` : inner;
      }
      if (tag === 'LI') {
        const parentTag = node.parentElement && node.parentElement.tagName ? node.parentElement.tagName.toUpperCase() : '';
        const indent = '  '.repeat(Math.max(0, listDepth - 1));
        const liText = inner.replace(/^\n+|\n+$/g, '').trim();
        return liText ? `${indent}${parentTag === 'OL' ? '1.' : '-'} ${liText}\n` : '';
      }
      if (tag === 'P' || tag === 'DIV') return inner.trim() ? `${inner.trim()}\n\n` : '\n';
      return inner;
    };

    const markdown = walk(rootEl, 0)
      .replace(/\u200B/g, '')
      .replace(/[ \t]+\n/g, '\n')
      .replace(/\n{3,}/g, '\n\n')
      .trim();

    return { markdown, images, highlights };
  }

  function extractIndexedGapBlocks(rootEl, sanitizeUrlFn) {
    const sanitizeUrl = typeof sanitizeUrlFn === 'function' ? sanitizeUrlFn : defaultSanitizeUrl;
    const images = [];
    const blocks = [];
    if (!rootEl) return { indexedMarkdown: '', blocks, images };

    const walkInline = node => {
      if (!node) return '';
      if (node.nodeType === 3) return node.textContent;
      if (node.nodeType !== 1) return '';
      const tag = node.tagName.toUpperCase();
      if (tag === 'IMG') {
        const src = sanitizeUrl(node.getAttribute('src'), true);
        if (!src) return '';
        const alt = (node.getAttribute('alt') || 'Note image').slice(0, 120);
        const idx = images.length + 1;
        const token = `[[IMAGE_${idx}]]`;
        images.push({ index: idx, token, src, alt });
        return ` ${token} `;
      }
      if (tag === 'BR') return ' ';
      if (tag === 'INPUT') return '';
      if (tag === 'LABEL' && node.classList && node.classList.contains('note-task')) {
        const cb = node.querySelector('input[type="checkbox"]');
        const txt = Array.from(node.childNodes).map(walkInline).join('').trim();
        return txt ? `[${cb && cb.checked ? 'x' : ' '}] ${txt}` : '';
      }
      const inner = Array.from(node.childNodes).map(walkInline).join('');
      if (tag === 'CODE') return inner.trim() ? `\`${inner.trim()}\`` : '';
      if (tag === 'PRE') {
        const codeTxt = readPrePlainText(node);
        return codeTxt ? `\`${codeTxt.slice(0, 140)}\`` : '';
      }
      if (tag === 'B' || tag === 'STRONG') return inner.trim() ? `**${inner.trim()}**` : '';
      if (tag === 'I' || tag === 'EM') return inner.trim() ? `*${inner.trim()}*` : '';
      if (tag === 'A') {
        const href = node.getAttribute('href') || '';
        return href ? `[${inner.trim() || href}](${href})` : inner;
      }
      return inner;
    };

    const pushBlock = (el, tag, prefix, rawText, listTag = '') => {
      const clean = String(rawText || '').replace(/\u200B/g, '').replace(/\s+/g, ' ').trim();
      if (!clean) return;
      const id = blocks.length;
      const line = `${prefix}${clean}`;
      blocks.push({ id, el, tag, listTag, text: clean, line });
    };

    Array.from(rootEl.childNodes).forEach(child => {
      if (child.nodeType === 3) {
        pushBlock(child, 'TEXT', '', child.textContent);
        return;
      }
      if (child.nodeType !== 1) return;
      const tag = child.tagName.toUpperCase();
      if (tag === 'UL' || tag === 'OL') {
        Array.from(child.children).forEach(li => {
          if (li.tagName && li.tagName.toUpperCase() === 'LI') {
            pushBlock(li, 'LI', tag === 'OL' ? '1. ' : '- ', walkInline(li), tag);
          }
        });
        return;
      }
      const text = walkInline(child);
      if (tag === 'H1') pushBlock(child, tag, '# ', text);
      else if (tag === 'H2') pushBlock(child, tag, '## ', text);
      else if (tag === 'H3' || tag === 'H4') pushBlock(child, tag, '### ', text);
      else if (tag === 'BLOCKQUOTE') pushBlock(child, tag, '> ', text);
      else pushBlock(child, tag, '', text);
    });

    const indexedMarkdown = blocks.map(b => `[B${b.id}] ${b.line}`).join('\n');
    return { indexedMarkdown, blocks, images };
  }

  function renderInlineMarkdown(rawText, sanitizeUrlFn, highlightColorMap) {
    const sanitizeUrl = typeof sanitizeUrlFn === 'function' ? sanitizeUrlFn : defaultSanitizeUrl;
    const codeSlots = [];
    let work = String(rawText || '').replace(/`([^`]+)`/g, (_, code) => {
      const slot = `\x00CODE${codeSlots.length}\x00`;
      codeSlots.push(`<code>${escHtml(code)}</code>`);
      return slot;
    });
    work = escHtml(work);
    work = work.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_, label, href) => {
      const cleanHref = sanitizeUrl(href, false);
      if (!cleanHref) return label;
      return `<a href="${escHtml(cleanHref)}" target="_blank" rel="noopener noreferrer">${label}</a>`;
    });
    work = work.replace(/==!([^=\n]+)!==/g, '<mark class="nt-hl-warn">$1</mark>');
    work = work.replace(/==\+([^=\n]+)\+==/g, '<mark class="nt-hl-tip">$1</mark>');
    work = work.replace(/==([^=\n]+)==/g, (_, hlTxt) => {
      const mapped = highlightColorMap && highlightColorMap.get(hlTxt.toLowerCase());
      if (mapped) return `<mark style="background-color:${escHtml(mapped)}">${hlTxt}</mark>`;
      return `<mark class="nt-hl-key">${hlTxt}</mark>`;
    });
    work = work.replace(/\{c:(accent|blue|green|amber|red|purple)\}([\s\S]*?)\{\/c\}/gi, (_, tone, txt) => `<span class="nt-c-${tone.toLowerCase()}">${txt}</span>`);
    work = work.replace(/~~([^~\n]+)~~/g, '<s>$1</s>');
    work = work.replace(/__([^_\n]+)__/g, '<u>$1</u>');
    work = work.replace(/\*\*([^*\n]+)\*\*/g, '<strong>$1</strong>');
    work = work.replace(/(^|[\s(>])\*([^\s*](?:[^*\n]*[^\s*])?)\*(?=[\s.,;:!?)]|$)/g, '$1<em>$2</em>');
    work = work.replace(/\x00CODE(\d+)\x00/g, (_, i) => codeSlots[Number(i)] || '');
    return work;
  }

  function markdownToSafeNoteHtml(md, sanitizeUrlFn, opts = {}) {
    const lines = String(md || '').replace(/\r\n?/g, '\n').split('\n');
    const out = [];
    let i = 0;
    const hlMap = opts.highlightColorMap || null;
    const ulAttr = opts.defaultBullet ? ` data-bullet="${escHtml(opts.defaultBullet)}"` : '';
    const olAttr = opts.defaultNum ? ` data-num="${escHtml(opts.defaultNum)}"` : '';

    const parseListBlock = () => {
      const rootTag = /^\s*\d+\.\s+/.test(lines[i]) ? 'ol' : 'ul';
      const items = [];
      const baseIndent = (lines[i].match(/^(\s*)/)?.[1] || '').length;

      while (i < lines.length) {
        const line = lines[i];
        const trimmed = line.trim();
        if (!trimmed) break;
        if (/^-\s*\[([ xX])\]\s+/.test(trimmed)) break;
        const mUl = line.match(/^(\s*)[-*+]\s+(.+)$/);
        const mOl = line.match(/^(\s*)\d+\.\s+(.+)$/);
        const m = mUl || mOl;
        if (!m) break;
        const indent = m[1].length;
        const curIsOl = Boolean(mOl);
        if (indent < baseIndent) break;
        if (indent === baseIndent && curIsOl !== (rootTag === 'ol')) break;
        if (indent > baseIndent) {
          const subHtml = parseListBlock();
          if (items.length) {
            items[items.length - 1] = items[items.length - 1].replace(/<\/li>$/, `${subHtml}</li>`);
          } else {
            out.push(subHtml);
          }
          continue;
        }
        items.push(`<li>${renderInlineMarkdown(m[2], sanitizeUrlFn, hlMap)}</li>`);
        i++;
      }

      const attr = rootTag === 'ul' ? ulAttr : olAttr;
      return `<${rootTag}${attr}>${items.join('')}</${rootTag}>`;
    };

    while (i < lines.length) {
      const line = lines[i];
      const trimmed = line.trim();

      if (!trimmed) {
        i++;
        continue;
      }

      if (/^```/.test(trimmed)) {
        const codeLines = [];
        i++;
        while (i < lines.length && !/^```/.test(lines[i].trim())) {
          codeLines.push(lines[i]);
          i++;
        }
        if (i < lines.length) i++;
        out.push(`<pre><code>${escHtml(codeLines.join('\n'))}</code></pre>`);
        continue;
      }

      if (/^([-*_]){3,}$/.test(trimmed)) {
        out.push('<hr>');
        i++;
        continue;
      }

      const hMatch = trimmed.match(/^(#{1,6})\s+(.+)$/);
      if (hMatch) {
        const level = Math.min(6, hMatch[1].length);
        out.push(`<h${level}>${renderInlineMarkdown(hMatch[2], sanitizeUrlFn, hlMap)}</h${level}>`);
        i++;
        continue;
      }

      if (/^>\s?/.test(trimmed)) {
        const qLines = [];
        while (i < lines.length && /^>\s?/.test(lines[i].trim())) {
          qLines.push(lines[i].trim().replace(/^>\s?/, ''));
          i++;
        }
        out.push(`<blockquote>${qLines.map(l => renderInlineMarkdown(l, sanitizeUrlFn, hlMap)).join('<br>')}</blockquote>`);
        continue;
      }

      if (/^-\s*\[([ xX])\]\s+/.test(trimmed)) {
        while (i < lines.length && /^-\s*\[([ xX])\]\s+/.test(lines[i].trim())) {
          const m = lines[i].trim().match(/^-\s*\[([ xX])\]\s+(.+)$/);
          const checked = m[1].toLowerCase() === 'x';
          out.push(`<p><label class="note-task${checked ? ' is-checked' : ''}"><input type="checkbox"${checked ? ' checked="checked"' : ''}><span>${renderInlineMarkdown(m[2], sanitizeUrlFn, hlMap)}</span></label></p>`);
          i++;
        }
        continue;
      }

      if (/^\s*[-*+]\s+/.test(line) || /^\s*\d+\.\s+/.test(line)) {
        out.push(parseListBlock());
        continue;
      }

      const paraLines = [];
      while (
        i < lines.length &&
        lines[i].trim() &&
        !/^(#{1,6}\s+|```|>\s?|([-*_]){3,}$)/.test(lines[i].trim()) &&
        !/^\s*([-*+]|\d+\.)\s+/.test(lines[i])
      ) {
        if (/^\[\[IMAGE_\d+\]\]$/i.test(lines[i].trim())) {
          if (paraLines.length) {
            out.push(`<p>${paraLines.map(l => renderInlineMarkdown(l, sanitizeUrlFn, hlMap)).join('<br>')}</p>`);
            paraLines.length = 0;
          }
          out.push(`<p>${lines[i].trim().toUpperCase()}</p>`);
          i++;
          continue;
        }
        paraLines.push(lines[i].trim());
        i++;
      }
      if (paraLines.length) {
        out.push(`<p>${paraLines.map(l => renderInlineMarkdown(l, sanitizeUrlFn, hlMap)).join('<br>')}</p>`);
      }
    }

    return out.join('');
  }

  function restoreImageTokensInHtml(html, images, sanitizeFn) {
    const imgList = Array.isArray(images) ? images : [];
    const seen = new Set();
    const buildImgTag = item => `<img src="${escHtml(item.src)}" alt="${escHtml(item.alt || 'Note image')}">`;

    let result = String(html || '');

    result = result.replace(/<p>(?:\s|<strong>|<em>|<b>|<i>|<u>)*\[\[\s*IMAGE_(\d+)\s*\]\](?:\s|<\/strong>|<\/em>|<\/b>|<\/i>|<\/u>)*<\/p>/gi, (m, numStr) => {
      const idx = Number(numStr);
      const item = imgList[idx - 1];
      if (!item) return '';
      seen.add(idx);
      return `<p>${buildImgTag(item)}</p>`;
    });

    result = result.replace(/\[\[\s*IMAGE_(\d+)\s*\]\]/gi, (m, numStr) => {
      const idx = Number(numStr);
      const item = imgList[idx - 1];
      if (!item) return '';
      seen.add(idx);
      return buildImgTag(item);
    });

    const appendedMissing = [];
    imgList.forEach(item => {
      if (!seen.has(item.index)) {
        appendedMissing.push(item.index);
        result += `<p>${buildImgTag(item)}</p>`;
      }
    });

    if (typeof sanitizeFn === 'function') {
      result = sanitizeFn(result);
    }

    return {
      html: result,
      totalImages: imgList.length,
      preservedCount: imgList.length,
      appendedMissing
    };
  }

  function chunkMarkdownBySections(markdown, maxChars = FORMAT_CHUNK_CHAR_LIMIT) {
    const raw = String(markdown || '').trim();
    if (raw.length <= maxChars) return [raw];
    const blocks = raw.split(/\n{2,}/);
    const chunks = [];
    let current = '';

    for (const blk of blocks) {
      const candidate = current ? `${current}\n\n${blk}` : blk;
      if (candidate.length > maxChars && current) {
        chunks.push(current);
        current = blk;
      } else if (!current && blk.length > maxChars) {
        // Split oversized block cleanly on line boundaries
        const lines = blk.split('\n');
        let lineBuf = '';
        for (const ln of lines) {
          const nextBuf = lineBuf ? `${lineBuf}\n${ln}` : ln;
          if (nextBuf.length > maxChars && lineBuf) {
            chunks.push(lineBuf);
            lineBuf = ln;
          } else {
            lineBuf = nextBuf;
          }
        }
        current = lineBuf;
      } else {
        current = candidate;
      }
    }
    if (current) chunks.push(current);
    return chunks.length ? chunks : [raw];
  }

  function extractMeaningfulTokens(md) {
    const clean = String(md || '')
      .replace(/\[\[\s*IMAGE_\d+\s*\]\]/gi, ' ')
      .replace(/https?:\/\/[^\s)]+/gi, ' ')
      .toLowerCase();
    return clean.match(/[a-z0-9]{2,}/g) || [];
  }

  function auditFormatRetention(beforeMd, afterMd, declutterInfo = null) {
    const beforeClean = String(beforeMd || '').replace(/\[\[\s*IMAGE_\d+\s*\]\]/gi, ' ').trim();
    const afterClean = String(afterMd || '').replace(/\[\[\s*IMAGE_\d+\s*\]\]/gi, ' ').trim();

    const beforeTokens = extractMeaningfulTokens(beforeClean);
    const afterSet = new Set(extractMeaningfulTokens(afterClean));
    const uniqueBefore = Array.from(new Set(beforeTokens));
    let kept = 0;
    uniqueBefore.forEach(tok => { if (afterSet.has(tok)) kept++; });
    const retentionPct = uniqueBefore.length ? Math.round((kept / uniqueBefore.length) * 100) : 100;

    const beforeWords = beforeClean ? beforeClean.split(/\s+/).length : 0;
    const afterWords = afterClean ? afterClean.split(/\s+/).length : 0;

    const beforeCmds = Array.from(new Set((String(beforeMd || '').match(/`([^`\n]+)`/g) || []).map(s => s.slice(1, -1).trim().toLowerCase()).filter(Boolean)));
    const afterLower = String(afterMd || '').toLowerCase();
    const missingCommands = beforeCmds.filter(c => !afterLower.includes(c));

    const beforeUrls = Array.from(new Set((String(beforeMd || '').match(/https?:\/\/[^\s)\]]+/gi) || []).map(u => u.toLowerCase())));
    const missingUrls = beforeUrls.filter(u => !afterLower.includes(u));

    const trimmedCount = declutterInfo
      ? ((Array.isArray(declutterInfo.duplicatesRemoved) ? declutterInfo.duplicatesRemoved.length : 0) +
         (Array.isArray(declutterInfo.clutterRemoved) ? declutterInfo.clutterRemoved.length : 0))
      : 0;
    const minRetention = trimmedCount > 0 ? 48 : 65;

    return {
      retentionPct,
      beforeWords,
      afterWords,
      missingCommands,
      missingUrls,
      hasDataLossRisk: (beforeWords >= 25 && retentionPct < minRetention) || missingCommands.length > 0 || missingUrls.length > 0
    };
  }

  function parseJsonResponse(rawText) {
    const cleaned = String(rawText || '')
      .trim()
      .replace(/^```(?:json)?\s*/i, '')
      .replace(/\s*```$/, '')
      .trim();
    try {
      return JSON.parse(cleaned);
    } catch {
      const firstBrace = cleaned.indexOf('{');
      const lastBrace = cleaned.lastIndexOf('}');
      if (firstBrace !== -1 && lastBrace > firstBrace) {
        return JSON.parse(cleaned.slice(firstBrace, lastBrace + 1));
      }
      throw new Error('Invalid JSON structure');
    }
  }

  function buildSystemInstruction(mode, lesson, noteHeading, imageCount, extraOpts = {}) {
    const focusItems = Array.isArray(lesson?.focus) ? lesson.focus.filter(Boolean) : [];
    const focusGuides = Array.isArray(lesson?.focusGuides) ? lesson.focusGuides : [];
    const objectives = focusItems.length
      ? focusItems.map((f, i) => {
          const g = focusGuides[i];
          const coverHint = (g && Array.isArray(g.cover) && g.cover[0]) ? ` — Expected: ${String(g.cover[0]).replace(/\s+/g, ' ').trim()}` : '';
          const skipHint = (g && g.skip) ? ` (Out of scope — do NOT flag: ${String(g.skip).replace(/\s+/g, ' ').trim()})` : '';
          return `[O${i + 1}] ${f}${coverHint}${skipHint}`;
        }).join('\n')
      : '[O1] Master core L1 Desktop Support troubleshooting concepts for this topic.';

    const currentTopicId = lesson?.id || lesson?.day || '';
    const currentTopicNum = lesson?.day || lesson?.schedDay || '';
    const currentModule = lesson?.module ? ` | ${lesson.module}` : '';
    const contextHeader = [
      'You are an L1 Desktop Support Engineer mentor coaching a fresher preparing for in-house corporate IT support interviews in India.',
      `Current Lesson: ${currentTopicId} (Topic ${currentTopicNum}${currentModule}) — ${lesson?.title || ''}`,
      lesson?.summary ? `Lesson Summary: ${lesson.summary}` : '',
      `FIXED Lesson Objectives (grade strictly against these ${Math.max(1, focusItems.length)} objectives):\n${objectives}`,
      `Student Note Heading: ${noteHeading || 'Study Notes'}`
    ].filter(Boolean).join('\n');

    const syllabusCatalog = Array.isArray(extraOpts.allTopics) && extraOpts.allTopics.length
      ? `\nFULL 45-TOPIC SYLLABUS (use exact Topic IDs like D01..D45 below when a note belongs to a different topic):\n${extraOpts.allTopics
          .map(tp => `- ${tp.id} (Topic ${tp.day || tp.schedDay}${tp.moduleIndex ? ` · Module ${tp.moduleIndex}` : ''}): ${tp.title}`)
          .join('\n')}`
      : '';

    if (mode === 'gaps') {
      return `${contextHeader}${syllabusCatalog}

Read ALL numbered blocks ([B0], [B1], ...) of the student's notes carefully.

TASK 1 — WRONG-TOPIC CHECK (Check First):
Compare each block ([B0], [B1], ...) against BOTH the Current Lesson above AND the Full 45-Topic Syllabus.
- If the ENTIRE note ("scope": "all") OR specific blocks ("scope": "section" with exact matching "blockIds") clearly cover a DIFFERENT syllabus topic instead of ${currentTopicId} (for example: DNS/DHCP/APIPA notes placed inside Motherboard/CPU/RAM, or Active Directory password reset placed inside Networking), flag them in "offTopicAlerts" with the exact matching string "suggestedTopicId" (e.g., "D14") from the syllabus list above.
- Do NOT flag brief normal prerequisite context or minor analogies as off-topic, and NEVER suggest ${currentTopicId} itself.

TASK 2 — STRICT OBJECTIVE-BY-OBJECTIVE AUDIT (NO MOVING GOALPOSTS):
You MUST grade EVERY SINGLE fixed objective [O1] through [O${Math.max(1, focusItems.length)}] above — do NOT skip any objective and do NOT invent extra objectives outside this fixed list!
Rules for each objective:
1. Mark "status": "covered" ONLY IF the student's actual on-topic note blocks genuinely explain or mention the core concept. You MUST copy a SHORT VERBATIM QUOTE (3–12 words directly from the student's text, without [B0] tags) into "evidence".
2. If the student's notes do NOT actually contain that concept (or only mention a passing word without explaining what it is/does), you MUST mark "status": "missing" and leave "evidence": "".
3. Never invent L2/L3 trivia or nitpick wording. NEVER mark an unmentioned objective as "covered".
4. For each "missing" objective, provide concise "detail", ready-to-insert "insertText" (with backticks around commands), best matching "targetBlockId" ([B0]/[B1]... or -1 if none), "placement" ("before" | "after" | "end"), and short "anchorHint" (2–5 words).

Return ONLY valid JSON matching this exact schema (notice: do NOT invent extra fields or skip any index):
{
  "verdict": "1 concise sentence summarizing exactly how many objectives are covered vs missing (or warning about wrong-topic notes).",
  "offTopicAlerts": [
    {
      "scope": "section",
      "blockIds": [2, 3],
      "suggestedTopicId": "D14",
      "excerpt": "Short 3-6 word summary of the misplaced note blocks",
      "reason": "1 concise sentence explaining why these notes belong in that topic section instead of ${currentTopicId}."
    }
  ],
  "objectiveAudit": [
    {
      "index": 1,
      "status": "missing",
      "evidence": "",
      "detail": "1 concise sentence explaining what the student needs to add for [O1].",
      "insertText": "Concise bullet text ready to insert directly into the student's notes.",
      "targetBlockId": -1,
      "placement": "end",
      "anchorHint": "End of notes"
    }
  ],
  "inaccuracies": ["Optional short correction if something written in the notes is technically wrong, otherwise empty array"]
}
Return "offTopicAlerts": [] whenever the notes belong to ${currentTopicId}. Never include [B0]/[B1] IDs or [[IMAGE_N]] tags inside evidence, insertText, anchorHint, or reason.`;
    }

    if (mode === 'format') {
      const chunkNote = extraOpts.chunkTotal > 1
        ? `This is section ${extraOpts.chunkIndex + 1} of ${extraOpts.chunkTotal} from a longer note. Deeply read, declutter, and style THIS entire section cleanly.`
        : 'Deeply read the student notes from start to finish, understand the topic & context, declutter noise, and craft study notes that look like an experienced human engineer designed them.';
      const imgRule = extraOpts.chunkImageTokens && extraOpts.chunkImageTokens.length
        ? `CRITICAL IMAGE RULE: Keep image marker(s) ${extraOpts.chunkImageTokens.join(', ')} intact on standalone lines in their exact logical place. NEVER alter, delete, or invent [[IMAGE_N]] markers.`
        : (imageCount > 0
          ? 'Keep any [[IMAGE_N]] marker present intact on its own line. Never invent new [[IMAGE_N]] markers.'
          : 'There are no images in this section.');
      const retryWarning = extraOpts.strictRetry
        ? '\nPREVIOUS OUTPUT DROPPED A COMMAND, URL, OR TOO MUCH CORE CONTENT. Restore EVERY command in `backticks`, URL, port, IP, error code, and unique technical fact while still merging true duplicates and trimming filler!'
        : '';
      const includeCatalogForFormat = !extraOpts.chunkIndex && syllabusCatalog;

      return `${contextHeader}${includeCatalogForFormat ? syllabusCatalog : ''}

TASK — SENIOR HUMAN-EDITOR CLEAN, DECLUTTER & STYLE NOTES:
${chunkNote}
${imgRule}${retryWarning}

STEP 1 — UNDERSTAND & DECLUTTER (Smart Cleanup):
- Merge repeated/duplicate sentences or bullets that explain the exact same point twice into ONE crystal-clear, concise bullet.
- Cut pure clutter & zero-value noise: filler intros ("basically", "as we all know", "in this section we will learn"), copy-pasted greetings/timestamps/video chatter, redundant restatements, and sentences irrelevant to L1 Desktop Support prep.
- Fix typos, grammar, and awkward wording into crisp, scannable English.
- STRICT PROTECTION: NEVER remove ANY unique technical fact, Windows/Linux command, CLI flag, path, port number, IP address, error code, troubleshooting step, URL ([text](url)), checklist item (- [ ] / - [x]), or [[IMAGE_N]] marker.

STEP 2 — PERFECT VISUAL HIERARCHY & HUMAN-LIKE STYLING:
Structure the notes so a fresher can revise the entire topic in 30 seconds before an interview:
- Headings: use \`## Section Title\` for major sections and \`### Sub-topic\` for sub-sections (skip H1 unless there is a true overarching title; never jump levels awkwardly).
- Short scannable bullets (\`- \`) and numbered steps (\`1. \`) for troubleshooting sequences. Wrap every command/path in \`backticks\` or fenced \`\`\` code blocks. Use \`> blockquote\` for key takeaways or rules of thumb.
- Purposeful styling tokens (use TASTEFULLY — NOT a rainbow! Keep ~80% clean default text so styled callouts genuinely pop):
  - Underline key rules / must-remember definitions sparingly: \`__underlined rule__\`
  - Highlight core exam terms (warm gold): \`==core term==\`
  - Highlight traps, "do NOT do this", critical errors (soft red): \`==!warning or trap!==\`
  - Highlight best fixes & verified solutions (soft green): \`==+quick fix/win+==\`
  - Inline text color ONLY for short key labels/terms (1–4 words):
    - \`{c:blue}protocols / OS parts{/c}\`
    - \`{c:green}healthy / working states{/c}\`
    - \`{c:amber}cautions / symptoms{/c}\`
    - \`{c:red}errors / failures{/c}\`
    - \`{c:accent}section lead labels{/c}\`
    - \`{c:purple}interview keywords{/c}\`
  - Never color whole sentences or mix highlight + color on the same word. Never output raw HTML tags.

STEP 3 — SELF-REVIEW BEFORE RETURNING:
Re-read your draft and verify: (a) zero duplicate points remain, (b) every command, port, URL & unique fact survived, (c) styling looks calm, intentional, and human-crafted.
${includeCatalogForFormat ? `STEP 4 — WRONG-TOPIC CHECK: If this note clearly belongs to a DIFFERENT syllabus Topic ID instead of ${currentTopicId}, populate "wrongTopicSuggestion": { "scope": "all" | "section", "suggestedTopicId": "<string like D14>", "excerpt": "<3-6 words>", "reason": "<1 short sentence>" }; otherwise set "wrongTopicSuggestion": null.` : ''}

Return ONLY valid JSON matching this exact schema:
{
  "summary": "${extraOpts.chunkIndex > 0 ? '' : '1 crisp interview-ready takeaway sentence.'}",
  "wrongTopicSuggestion": null,
  "changesMade": {
    "duplicatesRemoved": ["Short 3-8 word description of each merged/removed duplicate (max 5, empty array if none)"],
    "clutterRemoved": ["Short 3-8 word description of each filler/unnecessary item cut (max 5, empty array if none)"],
    "stylingApplied": "1 short phrase describing hierarchy & styling (e.g., 3 H2 sections, underlined 3 rules, highlighted 2 traps)",
    "editorialReviewNote": "1 concise sentence confirming the final note is clean, decluttered, and interview-ready."
  },
  "formattedMarkdown": "Complete decluttered, beautifully structured & styled Markdown."
}`;
    }

    if (mode === 'quiz') {
      return `${contextHeader}

Generate 5 realistic L1 Desktop Support Engineer interview questions strictly grounded in the student's notes and this lesson's core concepts (mix conceptual, practical troubleshooting, and command checks).
Return ONLY valid JSON matching this exact schema:
{
  "questions": [
    {
      "type": "Conceptual | Troubleshooting | Command Check",
      "question": "Clear interview question",
      "answer": "Concise 2-4 sentence L1 interview-ready answer referencing exact checks/commands where helpful."
    }
  ]
}`;
    }

    return contextHeader;
  }

  function makeAiError(code, message, canUpdateKey) {
    const err = new Error(message);
    err.code = code;
    err.canUpdateKey = Boolean(canUpdateKey);
    return err;
  }

  function extractCandidateText(candidate) {
    if (!candidate || !candidate.content || !Array.isArray(candidate.content.parts)) return '';
    // Skip Gemini 3.x / 4 internal thought parts so thinking traces never corrupt JSON output
    return candidate.content.parts
      .filter(p => p && !p.thought && typeof p.text === 'string')
      .map(p => p.text)
      .join('\n')
      .trim();
  }

  async function fetchGeminiModelAttempt({ model, systemInstruction, userText, responseMimeType, maxOutputTokens, apiKey, signal }) {
    const url = `${ENDPOINT_BASE}/${encodeURIComponent(model)}:generateContent?key=${encodeURIComponent(apiKey)}`;
    // Modern Gemini 3.5+ / 4 payload: omit deprecated temperature/top_p/top_k and use systemInstruction cleanly
    const generationConfig = { maxOutputTokens: maxOutputTokens || 8192 };
    if (responseMimeType) generationConfig.responseMimeType = responseMimeType;

    const payload = {
      contents: [{ role: 'user', parts: [{ text: userText }] }],
      generationConfig
    };
    if (systemInstruction) {
      payload.systemInstruction = { parts: [{ text: systemInstruction }] };
    }

    const attemptCtrl = new AbortController();
    let timedOut = false;
    const timer = setTimeout(() => {
      timedOut = true;
      attemptCtrl.abort();
    }, REQUEST_TIMEOUT_MS);
    const onOuterAbort = () => attemptCtrl.abort();
    if (signal) {
      if (signal.aborted) { clearTimeout(timer); throw makeAiError('ABORTED', 'AI request was cancelled.', false); }
      signal.addEventListener('abort', onOuterAbort, { once: true });
    }

    let res;
    try {
      res = await fetch(url, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
        signal: attemptCtrl.signal
      });
    } catch (fetchErr) {
      clearTimeout(timer);
      if (signal) signal.removeEventListener('abort', onOuterAbort);
      if (timedOut) {
        const err = makeAiError('TIMEOUT', `${model} timed out after 35s.`, false);
        err.retryable = true;
        throw err;
      }
      if (fetchErr && fetchErr.name === 'AbortError') {
        throw makeAiError('ABORTED', 'AI request was cancelled.', false);
      }
      throw makeAiError('NETWORK', 'Network error while reaching Google Gemini API. Check your internet connection and retry.', false);
    }
    clearTimeout(timer);
    if (signal) signal.removeEventListener('abort', onOuterAbort);

    let json = null;
    try { json = await res.json(); } catch { json = null; }

    if (!res.ok) {
      const apiMsg = json && json.error && json.error.message ? String(json.error.message) : `HTTP ${res.status}`;
      // Stop immediately on invalid API keys instead of burning fallback calls
      if (res.status === 401 || res.status === 403 || /api key not valid|api_key_invalid|invalid api key/i.test(apiMsg)) {
        throw makeAiError('INVALID_KEY', `Gemini rejected your API key (${apiMsg}). Update your key and try again.`, true);
      }
      if (res.status === 404 || /not found|not supported for generatecontent|deprecated/i.test(apiMsg)) {
        const err = makeAiError('MODEL_UNAVAILABLE', `${model} is unavailable for this key (${apiMsg}).`, false);
        err.retryable = true;
        throw err;
      }
      if (res.status === 429) {
        const err = makeAiError('QUOTA', `Rate limit or quota reached on ${model}.`, false);
        err.retryable = true;
        throw err;
      }
      if (res.status >= 500) {
        const err = makeAiError('OVERLOADED', `Google Gemini (${model}) is temporarily busy (${res.status}).`, false);
        err.retryable = true;
        throw err;
      }
      if (res.status === 400) {
        const err = makeAiError('BAD_REQUEST', `Gemini request error (${model}): ${apiMsg}`, false);
        err.retryable = true;
        throw err;
      }
      throw makeAiError('API_ERROR', `Gemini API error (${res.status}): ${apiMsg}`, false);
    }

    const candidate = json && json.candidates && json.candidates[0];
    if (!candidate) {
      const err = makeAiError('EMPTY', `${model} returned no response candidate.`, false);
      err.retryable = true;
      throw err;
    }
    if (candidate.finishReason === 'SAFETY') {
      throw makeAiError('SAFETY', 'Response was blocked by Gemini safety filters. Adjust wording and retry.', false);
    }
    if (candidate.finishReason === 'MAX_TOKENS') {
      const err = makeAiError('TRUNCATED', `${model} hit token limits before finishing this note.`, false);
      err.retryable = true;
      throw err;
    }

    const rawText = extractCandidateText(candidate);
    if (!rawText) {
      const err = makeAiError('EMPTY', `${model} returned an empty response.`, false);
      err.retryable = true;
      throw err;
    }
    return { model, rawText };
  }

  async function callGeminiRaw({ systemPrompt, userPrompt, apiKey, responseMimeType, maxOutputTokens, signal, modelPreference }) {
    const key = String(apiKey || '').trim();
    if (!key) {
      throw makeAiError('MISSING_KEY', 'Add your Gemini API key to run AI features directly inside TierOne.', true);
    }
    const chain = resolveModelChain(modelPreference);
    let lastErr = null;

    for (let i = 0; i < chain.length; i++) {
      const model = chain[i];
      try {
        return await fetchGeminiModelAttempt({
          model,
          systemInstruction: systemPrompt || '',
          userText: userPrompt || '',
          responseMimeType: responseMimeType || '',
          maxOutputTokens: maxOutputTokens || 8192,
          apiKey: key,
          signal
        });
      } catch (err) {
        lastErr = err;
        if (err?.code === 'ABORTED' || err?.code === 'INVALID_KEY' || err?.code === 'NETWORK' || err?.code === 'SAFETY') {
          throw err;
        }
        if (!err?.retryable || i === chain.length - 1) {
          throw err;
        }
      }
    }
    throw lastErr || makeAiError('API_ERROR', 'All free Gemini models are temporarily unavailable. Please retry in a moment.', false);
  }

  async function requestSingleGeminiCall({ mode, lesson, noteHeading, markdown, imageCount, apiKey, signal, model, extraOpts }) {
    const instruction = buildSystemInstruction(mode, lesson, noteHeading, imageCount || 0, extraOpts || {});
    const chain = model ? [model, ...MODEL_FALLBACK_CHAIN.filter(m => m !== model)] : resolveModelChain();
    let lastErr = null;

    for (let i = 0; i < chain.length; i++) {
      const activeModel = chain[i];
      try {
        const { model: usedModel, rawText } = await fetchGeminiModelAttempt({
          model: activeModel,
          systemInstruction: instruction,
          userText: `STUDENT NOTES:\n${markdown}`,
          responseMimeType: 'application/json',
          maxOutputTokens: 8192,
          apiKey,
          signal
        });
        try {
          const parsed = parseJsonResponse(rawText);
          return { model: usedModel, data: parsed };
        } catch {
          const parseErr = makeAiError('PARSE', `Could not parse structured JSON from ${usedModel}.`, false);
          parseErr.retryable = true;
          throw parseErr;
        }
      } catch (err) {
        lastErr = err;
        if (err?.code === 'ABORTED' || err?.code === 'INVALID_KEY' || err?.code === 'NETWORK' || err?.code === 'SAFETY') {
          throw err;
        }
        if (!err?.retryable || i === chain.length - 1) {
          if (err?.code === 'QUOTA') {
            throw makeAiError('QUOTA', 'Free-tier Gemini quota reached across all models (4 Hydrogen, 3.8 Flash, 3.5 Flash-Lite). Wait a minute and click Retry.', false);
          }
          if (err?.code === 'OVERLOADED') {
            throw makeAiError('OVERLOADED', 'Google Gemini servers are temporarily busy across all fallback models. Click Retry in a moment.', false);
          }
          if (err?.code === 'PARSE') {
            throw makeAiError('PARSE', 'Could not parse structured AI response after trying fallback models. Click Retry to run again.', false);
          }
          throw err;
        }
      }
    }
    throw lastErr || makeAiError('API_ERROR', 'Unable to reach Gemini right now. Click Retry.', false);
  }

  function normalizeGapText(str) {
    return String(str || '')
      .replace(/\[B\d+\]/gi, ' ')
      .replace(/\[\[\s*IMAGE_\d+\s*\]\]/gi, ' ')
      .toLowerCase()
      .replace(/[^a-z0-9/.\-]+/g, ' ')
      .replace(/\s+/g, ' ')
      .trim();
  }

  function evidenceMatchesNotes(evidence, notesNorm) {
    const evNorm = normalizeGapText(evidence);
    if (!evNorm || evNorm.length < 3 || !notesNorm) return false;
    if (notesNorm.includes(evNorm)) return true;
    const stop = new Set(['the', 'and', 'for', 'are', 'but', 'not', 'you', 'all', 'can', 'has', 'was', 'one', 'our', 'out', 'its', 'that', 'this', 'with', 'from', 'into', 'when', 'what', 'how', 'used', 'using']);
    const tokens = Array.from(new Set(evNorm.split(' ').filter(t => t.length >= 2 && !stop.has(t))));
    if (!tokens.length) return false;
    if (tokens.length === 1) return notesNorm.includes(tokens[0]);
    const hits = tokens.filter(tok => notesNorm.includes(tok)).length;
    return (hits / tokens.length) >= 0.6;
  }

  function normalizeGapAuditResponse(rawData, lesson, markdown) {
    const data = (rawData && typeof rawData === 'object') ? rawData : {};
    const focusItems = Array.isArray(lesson?.focus) ? lesson.focus.filter(Boolean) : [];
    const focusGuides = Array.isArray(lesson?.focusGuides) ? lesson.focusGuides : [];
    const offTopicAlerts = Array.isArray(data.offTopicAlerts) ? data.offTopicAlerts.filter(Boolean) : [];
    const inaccuracies = Array.isArray(data.inaccuracies) ? data.inaccuracies.filter(Boolean) : [];
    const hasAllOffTopic = offTopicAlerts.some(a => a && a.scope === 'all');

    // Legacy fallback if a cached/mock response lacks objectiveAudit
    if (!Array.isArray(data.objectiveAudit) || !focusItems.length) {
      const coveredWell = Array.isArray(data.coveredWell) ? data.coveredWell.filter(Boolean) : [];
      const missingTopics = Array.isArray(data.missingTopics) ? data.missingTopics.filter(Boolean) : [];
      return {
        ...data,
        coveredWell,
        missingTopics,
        inaccuracies,
        offTopicAlerts,
        coveredCount: coveredWell.length,
        totalObjectives: focusItems.length || (coveredWell.length + missingTopics.length),
        isComplete: missingTopics.length === 0 && inaccuracies.length === 0 && offTopicAlerts.length === 0
      };
    }

    const notesNorm = normalizeGapText(markdown);
    const byIdx = new Map();
    data.objectiveAudit.forEach(item => {
      if (!item || typeof item !== 'object') return;
      const idx = Number(item.index);
      if (Number.isInteger(idx) && idx >= 1 && idx <= focusItems.length && !byIdx.has(idx)) {
        byIdx.set(idx, item);
      }
    });

    const coveredWell = [];
    const missingTopics = [];
    const verifiedAudit = [];

    for (let i = 1; i <= focusItems.length; i++) {
      const title = String(focusItems[i - 1]).trim();
      const guide = focusGuides[i - 1];
      const guideCover = (guide && Array.isArray(guide.cover) && guide.cover[0]) ? String(guide.cover[0]).replace(/\s+/g, ' ').trim() : '';
      const entry = byIdx.get(i) || null;
      const claimedCovered = entry && String(entry.status || '').toLowerCase() === 'covered';
      const evidenceOk = claimedCovered && evidenceMatchesNotes(entry.evidence, notesNorm);

      if (claimedCovered && evidenceOk) {
        coveredWell.push(title);
        verifiedAudit.push({ index: i, title, status: 'covered', evidence: String(entry.evidence || '').trim() });
      } else {
        const fallbackDetail = guideCover || `Cover this core L1 objective clearly: ${title}.`;
        const detail = (entry && entry.detail && String(entry.detail).trim()) ? String(entry.detail).trim() : fallbackDetail;
        const insertText = (entry && entry.insertText && String(entry.insertText).trim()) ? String(entry.insertText).trim() : `**${title}:** ${guideCover || detail}`;
        missingTopics.push({
          objectiveIndex: i,
          title,
          detail,
          insertText,
          targetBlockId: (entry && Number.isInteger(Number(entry.targetBlockId))) ? Number(entry.targetBlockId) : -1,
          placement: (entry && ['before', 'after', 'end'].includes(entry.placement)) ? entry.placement : 'end',
          anchorHint: (entry && entry.anchorHint && String(entry.anchorHint).trim()) ? String(entry.anchorHint).trim() : 'End of notes'
        });
        verifiedAudit.push({ index: i, title, status: 'missing', evidence: '' });
      }
    }

    const effectiveMissing = hasAllOffTopic ? [] : missingTopics;
    const isComplete = effectiveMissing.length === 0 && inaccuracies.length === 0 && offTopicAlerts.length === 0;
    const verdict = isComplete
      ? `All ${focusItems.length} core objectives for ${lesson?.id || 'this topic'} are covered with evidence in your notes.`
      : (hasAllOffTopic
        ? (String(data.verdict || '').trim() || 'These notes belong in a different topic section.')
        : `${coveredWell.length} of ${focusItems.length} core objectives covered — ${effectiveMissing.length} missing.`);

    return {
      ...data,
      verdict,
      offTopicAlerts,
      inaccuracies,
      coveredWell,
      missingTopics: effectiveMissing,
      objectiveAudit: verifiedAudit,
      coveredCount: coveredWell.length,
      totalObjectives: focusItems.length,
      isComplete
    };
  }

  async function callGeminiNotesApi({ mode, lesson, allTopics, noteHeading, markdown, imageCount, apiKey, signal, model }) {
    const key = String(apiKey || '').trim();
    if (!key) {
      throw makeAiError('MISSING_KEY', 'Add your Gemini API key to run Study Notes AI directly inside TierOne.', true);
    }

    if (mode !== 'format') {
      const resp = await requestSingleGeminiCall({
        mode,
        lesson,
        noteHeading,
        markdown,
        imageCount,
        apiKey: key,
        signal,
        model,
        extraOpts: { allTopics }
      });
      if (mode === 'gaps') {
        resp.data = normalizeGapAuditResponse(resp.data, lesson, markdown);
      }
      return resp;
    }

    const chunks = chunkMarkdownBySections(markdown, FORMAT_CHUNK_CHAR_LIMIT);
    const formattedParts = [];
    let summary = '';
    let wrongTopicSuggestion = null;
    const duplicatesRemoved = [];
    const clutterRemoved = [];
    const stylingNotes = [];
    let editorialReviewNote = '';
    let activeModel = model || DEFAULT_MODEL;

    for (let idx = 0; idx < chunks.length; idx++) {
      const chunkText = chunks[idx];
      const chunkImgs = Array.from(new Set(chunkText.match(/\[\[\s*IMAGE_\d+\s*\]\]/gi) || []));
      let resp = await requestSingleGeminiCall({
        mode: 'format',
        lesson,
        noteHeading,
        markdown: chunkText,
        imageCount,
        apiKey: key,
        signal,
        model,
        extraOpts: { chunkIndex: idx, chunkTotal: chunks.length, chunkImageTokens: chunkImgs, strictRetry: false, allTopics }
      });
      activeModel = resp.model || activeModel;

      let partMd = String(resp.data?.formattedMarkdown || '').trim();
      let chunkAudit = auditFormatRetention(chunkText, partMd, resp.data?.changesMade || null);

      // Self-correction retry only if a command, URL, or core body was actually dropped
      if (chunkAudit.hasDataLossRisk) {
        const retryResp = await requestSingleGeminiCall({
          mode: 'format',
          lesson,
          noteHeading,
          markdown: chunkText,
          imageCount,
          apiKey: key,
          signal,
          model,
          extraOpts: { chunkIndex: idx, chunkTotal: chunks.length, chunkImageTokens: chunkImgs, strictRetry: true, allTopics }
        });
        const retryMd = String(retryResp.data?.formattedMarkdown || '').trim();
        const retryAudit = auditFormatRetention(chunkText, retryMd, retryResp.data?.changesMade || null);
        if (retryMd && (retryAudit.missingCommands.length < chunkAudit.missingCommands.length || retryAudit.retentionPct >= chunkAudit.retentionPct)) {
          partMd = retryMd;
          resp = retryResp;
        }
      }

      const cm = resp.data?.changesMade;
      if (cm && typeof cm === 'object') {
        if (Array.isArray(cm.duplicatesRemoved)) duplicatesRemoved.push(...cm.duplicatesRemoved.filter(Boolean));
        if (Array.isArray(cm.clutterRemoved)) clutterRemoved.push(...cm.clutterRemoved.filter(Boolean));
        if (cm.stylingApplied) stylingNotes.push(String(cm.stylingApplied).trim());
        if (idx === 0 && cm.editorialReviewNote) editorialReviewNote = String(cm.editorialReviewNote).trim();
      }
      if (idx === 0) {
        if (resp.data?.summary) summary = String(resp.data.summary).trim();
        if (resp.data?.wrongTopicSuggestion && typeof resp.data.wrongTopicSuggestion === 'object') {
          wrongTopicSuggestion = resp.data.wrongTopicSuggestion;
        }
      }
      if (partMd) formattedParts.push(partMd);
    }

    const combinedMarkdown = formattedParts.join('\n\n').trim();
    const changesMade = {
      duplicatesRemoved: Array.from(new Set(duplicatesRemoved)).slice(0, 6),
      clutterRemoved: Array.from(new Set(clutterRemoved)).slice(0, 6),
      stylingApplied: stylingNotes[0] || '',
      editorialReviewNote
    };
    const audit = auditFormatRetention(markdown, combinedMarkdown, changesMade);

    return {
      model: activeModel,
      data: {
        summary,
        wrongTopicSuggestion,
        changesMade,
        formattedMarkdown: combinedMarkdown,
        audit: { ...audit, chunksProcessed: chunks.length }
      }
    };
  }

  global.TierOneAiNotes = {
    DEFAULT_MODEL,
    MODEL_FALLBACK_CHAIN,
    NOTES_KEY_STORAGE,
    NOTES_MODEL_STORAGE,
    getGeminiApiKey,
    hasDedicatedNotesKey,
    saveGeminiApiKey,
    clearGeminiApiKey,
    getModelPreference,
    saveModelPreference,
    resolveModelChain,
    getPreferredModelLabel,
    extractNotesWithImageTokens,
    extractIndexedGapBlocks,
    renderInlineMarkdown,
    markdownToSafeNoteHtml,
    restoreImageTokensInHtml,
    auditFormatRetention,
    chunkMarkdownBySections,
    normalizeGapAuditResponse,
    callGeminiRaw,
    callGeminiNotesApi
  };
})(typeof window !== 'undefined' ? window : globalThis);
