import unittest
from pathlib import Path
from lupa import LuaRuntime


class DiscoveryWatchTests(unittest.TestCase):
    def setUp(self):
        self.lua = LuaRuntime(unpack_returned_tuples=True)
        self.lua.execute('''
          logs, counts, calls = {}, {}, 0
          x,y,z = -2633.1,-7159.4,-46
          loading = false
          buffer = {
            create=function() return {} end,
            writeu32=function(b,o,v) b[o]=v end,
            fill=function(b) b[0]=0 end,
            readi32=function(b) return b[0] or 0 end,
            readu8=function(b) return b[0] or 0 end
          }
          stat_value, discovery_value = 0, false
          vise = {log=function(s) table.insert(logs,s) end, native={
            handle_valid=function(h) return h==1 end,
            call=function(name,sig,...)
              if name=="DLC::GET_IS_LOADING_SCREEN_ACTIVE" then return loading end
              if name=="STREAMING::IS_PLAYER_SWITCH_IN_PROGRESS" then return false end
              if name=="PLAYER::IS_PLAYER_PLAYING" then return true end
              if name=="PLAYER::PLAYER_PED_ID" then return 1 end
              if name=="ENTITY::GET_ENTITY_COORDS" then return x,y,z end
              if name=="COLLECTABLE::_COLLECTABLE_GET_NUM_FOUND" then
                calls=calls+1; return counts[(...)] or 0
              end
              if name=="STATS::STAT_ID_GET_INT" then
                local id,out=...; assert(id[0]==0xbb8d6a51 and id[8]==0x5b5eeffe)
                out[0]=stat_value; return true
              end
              if name=="STATS::STAT_ID_GET_BOOL" then return false end
              if name=="PLAYER::_GET_HAS_PLAYER_DISCOVERED_CHARACTER_NAME_SP" then
                local player,kind,key=...; assert(player==0 and kind==5)
                return discovery_value
              end
              error(name)
            end}, on_tick=function(fn) tick=fn end}
        ''')
        self.lua.execute(Path(__file__).with_name('discovery-watch.luau').read_text('utf8'))

    def test_stat_and_discovery_changes_are_observed(self):
        self.lua.execute("""
          for i=1,16 do tick(0.5) end
          stat_value, discovery_value = 1, true
          for i=1,16 do tick(0.5) end
          local stat, discovery = false, false
          for _,s in ipairs(logs) do
            if s:find("site=unique-weapon",1,true) then stat=true end
            if s:find("site=weapon-discovery",1,true) then discovery=true end
          end
          assert(stat and discovery)
        """)

    def test_noche_change_captures_same_frame_position_once(self):
        self.lua.execute('''
          tick(0.5); tick(0.016)
          calls=0; counts[0xad2576d1]=1; x,y,z=-2631.42,-7153.31,-47.8
          tick(0.016)
          assert(calls==7)
          local found=0
          for _,s in ipairs(logs) do
            if s:find("fast change",1,true) and s:find("AD2576D1",1,true)
              and s:find("-2631.420,-7153.310,-47.800",1,true) then found=found+1 end
          end
          assert(found==1); tick(0.016)
          local after=0
          for _,s in ipairs(logs) do if s:find("fast change",1,true) then after=after+1 end end
          assert(after==1)
        ''')

    def test_loading_resets_without_pickup(self):
        self.lua.execute('''
          tick(0.5); tick(0.016); loading=true; counts[0xad2576d1]=1
          tick(0.016); loading=false; tick(0.5); tick(0.016)
          for _,s in ipairs(logs) do assert(not s:find("fast change",1,true)) end
        ''')

    def test_ocio_changes_use_nearby_fast_poll(self):
        self.lua.execute('''
          x,y,z=-494,-5276,-29
          tick(0.5); tick(0.016)
          calls=0; counts[0xcd743e73]=1
          tick(0.016)
          assert(calls==4)
          local found=0
          for _,s in ipairs(logs) do
            if s:find("fast change",1,true) and s:find("site=nuestra_senora_del_ocio",1,true)
              and s:find("CD743E73",1,true) then found=found+1 end
          end
          assert(found==1)
        ''')

    def test_belpoint_changes_use_nearby_fast_poll(self):
        self.lua.execute('''
          x,y,z=-7623.6,-867,-26
          tick(0.5); tick(0.016)
          calls=0; counts[0x3a2885ac]=1
          tick(0.016)
          assert(calls==5)
          local found=0
          for _,s in ipairs(logs) do
            if s:find("fast change",1,true) and s:find("site=belpoint_strait",1,true)
              and s:find("3A2885AC",1,true) then found=found+1 end
          end
          assert(found==1)
        ''')

    def test_history_retains_positions_before_delayed_change(self):
        self.lua.execute("""
          tick(0.5)
          x,y,z=-2620,-7150,-45
          for i=1,4 do tick(0.1) end
          counts[0x020141eb]=1
          tick(0.1)
          local found=false
          for _,s in ipairs(logs) do
            if s:find("position history",1,true) and s:find("020141EB",1,true)
              and s:find("-2633.100,-7159.400,-46.000",1,true)
              and s:find("-2620.000,-7150.000,-45.000",1,true) then found=true end
          end
          assert(found)
        """)

    def test_history_does_not_cross_loading_screen(self):
        self.lua.execute("""
          for i=1,6 do tick(0.1) end
          loading=true; tick(0.5)
          loading=false; x,y,z=-2630,-7150,-45
          tick(0.5); tick(0.016); counts[0xad2576d1]=1; tick(0.1)
          local found=false
          for _,s in ipairs(logs) do
            if s:find("position history",1,true) and s:find("AD2576D1",1,true) then
              found=true; assert(not s:find("-2633.100,-7159.400,-46.000",1,true))
            end
          end
          assert(found)
        """)

    def test_long_position_history_is_split_into_complete_log_lines(self):
        self.lua.execute("""
          for i=1,40 do tick(0.1) end
          counts[0x33e01129]=1
          for i=1,35 do x=x+0.1; tick(0.1) end
          local lines, samples, latest = 0, 0, false
          for _,s in ipairs(logs) do
            if s:find("position history",1,true) and s:find("33E01129",1,true) then
              assert(#s<=220 and s:sub(-1)=="]")
              lines=lines+1
              for age in s:gmatch("([%d.]+)s:") do
                samples=samples+1
                if tonumber(age)<=0.2 then latest=true end
              end
            end
          end
          assert(lines>1 and samples>10 and latest)
        """)
