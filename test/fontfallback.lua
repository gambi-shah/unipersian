-- Inspect the shaped glyph in the test's box, including nested boxes.
return {check = function(label, expected, size, code)
  local found = false
  local function visit(head)
    for n in node.traverse(head) do
      if n.id == node.id('glyph') and n.char == code then
        local f = font.getfont(n.font)
        assert(f and f.fullname and f.fullname:find(expected, 1, true), label .. ': wrong font: ' .. tostring(f and f.fullname))
        assert(math.abs(f.size / 65536 - size) < 0.15, label .. ': wrong size: ' .. tostring(f.size / 65536))
        found = true
      elseif (n.id == node.id('hlist') or n.id == node.id('vlist')) and n.head then
        visit(n.head)
      end
    end
  end
  visit(tex.box[0].head)
  assert(found, label .. ': glyph not found')
end}
