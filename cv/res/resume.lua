-- Map the resume's few Markdown conventions onto each output format.
--
--   ::: contact ... :::          contact line under the name
--   **EMPLOYER**, City [dates]{.dates}   company line, dates flush right
--   the paragraph after it       job title
--
-- HTML: CSS styles these from their classes/structure. The filter marks the
-- job title paragraph, groups each role (company line, title, bullets) into a
-- div.job so the screen layout can draw it as a timeline entry, and wraps
-- metrics ("7x", "300%", "$300M", "1,000+") in span.num so they can stand out.
--
-- DOCX: Word has no CSS, so each convention gets a named style from
-- res/reference.docx (built by make-reference.py) via pandoc's custom-style
-- attribute, and the dates sit after a tab that the Company Line style
-- right-aligns at the margin. Everything stays plain paragraphs and runs --
-- no tables, text boxes, or headers -- so ATS parsers read it in order.

local docx = FORMAT:match("docx") ~= nil

local function is_company_line(blk)
  if blk.t ~= "Para" then return false end
  for _, el in ipairs(blk.content) do
    if el.t == "Span" and el.classes:includes("dates") then return true end
  end
  return false
end

local function styled(style, blk)
  return pandoc.Div({ blk }, { ["custom-style"] = style })
end

local function company_line(para)
  local out = pandoc.List()
  for _, el in ipairs(para.content) do
    if el.t == "Span" and el.classes:includes("dates") then
      -- drop trailing spaces before the tab
      while #out > 0 and (out[#out].t == "Space" or out[#out].t == "SoftBreak") do
        out:remove()
      end
      out:insert(pandoc.RawInline("openxml", "<w:r><w:tab/></w:r>"))
      out:insert(pandoc.Span(el.content, { ["custom-style"] = "Dates" }))
    else
      out:insert(el)
    end
  end
  return styled("Company Line", pandoc.Para(out))
end

-- Group each company line and the blocks after it, up to the next company
-- line or heading, into a div.job.
local function group_jobs(blocks)
  local out, job = pandoc.List(), nil
  for _, blk in ipairs(blocks) do
    if is_company_line(blk) then
      job = pandoc.Div({ blk }, { class = "job" })
      out:insert(job)
    elseif job and blk.t ~= "Header" then
      job.content:insert(blk)
    else
      job = nil
      out:insert(blk)
    end
  end
  return out
end

function Blocks(blocks)
  local out = pandoc.List()
  local after_company = false
  for _, blk in ipairs(blocks) do
    if is_company_line(blk) then
      out:insert(docx and company_line(blk) or blk)
      after_company = true
    elseif after_company and blk.t == "Para" then
      if docx then
        out:insert(styled("Job Title", blk))
      else
        out:insert(pandoc.Div({ blk }, { class = "role" }))
      end
      after_company = false
    else
      out:insert(blk)
      after_company = false
    end
  end
  return docx and out or group_jobs(out)
end

-- A metric: digits with a multiplier/percent/plus suffix, or a currency
-- prefix. Plain numbers and years ("2024", "2012-2017") don't qualify.
local function metric(s)
  local lead, body, rest = s:match("^([%(]?)(%$?%d[%d,%.]*[%%xKM]?%+?)(.*)$")
  if not body then return nil end
  if not (body:find("^%$") or body:find("[%%xKM+]$")) then return nil end
  return lead, body, rest
end

function Str(el)
  if docx then return nil end
  local lead, body, rest = metric(el.text)
  if not body then return nil end
  local out = pandoc.List()
  if lead ~= "" then out:insert(pandoc.Str(lead)) end
  out:insert(pandoc.Span({ pandoc.Str(body) }, { class = "num" }))
  if rest ~= "" then out:insert(pandoc.Str(rest)) end
  return out
end

function Div(div)
  if docx and div.classes:includes("contact") then
    div.attributes["custom-style"] = "Contact"
    return div
  end
end
