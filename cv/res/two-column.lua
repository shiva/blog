-- Render the .main / .sidebar layout divs as a two-column table.
--
-- The HTML output places these divs with CSS grid, but the docx writer has no
-- CSS and just flows them one after another, which is why the DOCX came out
-- single-column. Word's own multi-column feature is the wrong tool: those are
-- snaking columns, so the main content would overflow into the sidebar. Word
-- resume sidebars are borderless tables, so that is what we emit here.

local main, side, rest = nil, nil, {}

function Pandoc(doc)
  for _, blk in ipairs(doc.blocks) do
    if blk.t == "Div" and blk.classes:includes("main") then
      main = blk.content
    elseif blk.t == "Div" and blk.classes:includes("sidebar") then
      side = blk.content
    else
      table.insert(rest, blk)
    end
  end

  -- Leave the document alone if it isn't the two-column shape we expect.
  if not (main and side) then return doc end

  -- Built directly rather than via SimpleTable so the table has no header
  -- row; SimpleTable would leave an empty row across the top of the page.
  local row = pandoc.Row({
    pandoc.Cell(pandoc.List(main)),
    pandoc.Cell(pandoc.List(side)),
  })

  local tbl = pandoc.Table(
    pandoc.Caption({}),
    { { pandoc.AlignDefault, 0.68 }, { pandoc.AlignDefault, 0.32 } },
    pandoc.TableHead({}),
    { pandoc.TableBody({ row }) },
    pandoc.TableFoot({})
  )

  local blocks = pandoc.List(rest)
  blocks:insert(tbl)
  return pandoc.Pandoc(blocks, doc.meta)
end
