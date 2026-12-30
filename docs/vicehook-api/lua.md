# Lua functions

I catalog all 286 `vh` functions from the ViceHook API reference, grouped by the official Lua guides. The version is the first ViceHook release that introduced each function.

## Call the game from Lua (natives)

| Function | Since |
| --- | --- |
| `vh.native` | 0.9.0 |
| `vh.buffer` | 0.12.0 |
| `vh.joaat` | 0.12.0 |
| `vh.model_hash` | 0.12.0 |
| `vh.mem_read` | 0.12.0 |
| `vh.game_base` | 0.12.0 |
| `vh.native_id` | 0.16.0 |
| `vh.mem_string` | 0.16.0 |

## Menu pages in Lua

| Function | Since |
| --- | --- |
| `vh.page` | 0.9.0 |
| `vh.back` | 0.9.0 |
| `vh.ask_text` | 0.9.0 |
| `vh.asking` | 0.31.0 |

## Keys, the pad and the mouse in a Lua mod

| Function | Since |
| --- | --- |
| `vh.hotkey` | 0.9.0 |
| `vh.on_frame` | 0.9.0 |
| `vh.key_down` | 0.12.0 |
| `vh.key_pressed` | 0.12.0 |
| `vh.on_key` | 0.12.0 |
| `vh.pad` | 0.12.0 |
| `vh.mouse` | 0.12.0 |
| `vh.block_input` | 0.12.0 |
| `vh.block_pad` | 0.32.0 |
| `vh.input_owner` | 0.21.0 |
| `vh.input_owner_close` | 0.21.0 |
| `vh.input_is_top` | 0.21.0 |
| `vh.input_claim` | 0.20.0 |
| `vh.input_release` | 0.20.0 |
| `vh.input_claims` | 0.20.0 |

## Lua mods: folder, manifest and limits

| Function | Since |
| --- | --- |
| `vh.notify` | 0.9.0 |
| `vh.log` | 0.9.0 |
| `vh.version` | 0.9.0 |
| `vh.session` | 0.9.0 |
| `vh.has` | 0.12.0 |
| `vh.perf` | 0.12.0 |
| `vh.platform` | 0.16.0 |
| `vh.stats` | 0.16.0 |

## Save settings and files in a Lua mod

| Function | Since |
| --- | --- |
| `vh.log_file` | 0.32.0 |
| `vh.read_file` | 0.9.0 |
| `vh.write_file` | 0.9.0 |
| `vh.settings` | 0.12.0 |
| `vh.json.encode` | 0.12.0 |
| `vh.json.decode` | 0.12.0 |
| `vh.store.get` | 0.12.0 |
| `vh.store.set` | 0.12.0 |
| `vh.store.delete` | 0.12.0 |
| `vh.config.get` | 0.32.0 |
| `vh.config.set` | 0.32.0 |
| `vh.store.keys` | 0.16.0 |
| `vh.store.clear` | 0.16.0 |

## Timers, waiting and events in a Lua mod

| Function | Since |
| --- | --- |
| `vh.ticks` | 0.9.0 |
| `vh.after` | 0.12.0 |
| `vh.every` | 0.12.0 |
| `vh.cancel` | 0.12.0 |
| `vh.wait` | 0.12.0 |
| `vh.game_time` | 0.12.0 |
| `vh.game_state` | 0.32.0 |
| `vh.on` | 0.12.0 |
| `vh.off` | 0.12.0 |
| `vh.emit` | 0.12.0 |
| `vh.hold_saves` | 0.12.0 |
| `vh.autosave_running` | 0.12.0 |
| `vh.cancel_all` | 0.16.0 |

## Spawn cars, people and objects from a Lua mod

| Function | Since |
| --- | --- |
| `vh.spawn_vehicle` | 0.9.0 |
| `vh.spawn_ped` | 0.9.0 |
| `vh.spawn_object` | 0.9.0 |
| `vh.delete_entity` | 0.31.0 |
| `vh.nearby` | 0.32.0 |
| `vh.world` | 0.32.0 |
| `vh.raycast` | 0.32.0 |
| `vh.world_to_screen` | 0.32.0 |
| `vh.model_key` | 0.9.0 |
| `vh.model_name` | 0.9.0 |
| `vh.find_model` | 0.9.0 |
| `vh.vehicles` | 0.35.0 |
| `vh.peds` | 0.35.0 |
| `vh.change_model` | 0.9.1 |
| `vh.back_to_own` | 0.9.1 |
| `vh.entity_owner` | 0.21.0 |
| `vh.entities_owned` | 0.21.0 |

## Change a car from a Lua mod: paint, parts, plate and wheels

| Function | Since |
| --- | --- |
| `vh.vehicle_parts` | 0.9.0 |
| `vh.add_part` | 0.9.0 |
| `vh.remove_part` | 0.9.0 |
| `vh.vehicle_pedal` | 0.29.2 |
| `vh.vehicle_wheels` | 0.29.2 |
| `vh.vehicle_plate` | 0.21.0 |
| `vh.vehicle_plate_set` | 0.21.0 |
| `vh.paint_nearest` | 0.27.0 |
| `vh.vehicle_paint_nearest` | 0.27.0 |

## Draw on the screen from a Lua mod

| Function | Since |
| --- | --- |
| `vh.text_width` | 0.12.0 |
| `vh.text_height` | 0.32.0 |
| `vh.texture` | 0.12.0 |
| `vh.thumb` | 0.22.0 |
| `vh.draw.rect` | 0.12.0 |
| `vh.draw.line` | 0.12.0 |
| `vh.draw.poly` | 0.12.0 |
| `vh.draw.text` | 0.12.0 |
| `vh.draw.image` | 0.12.0 |
| `vh.draw.text_styled` | 0.21.0 |
| `vh.draw.layer` | 0.21.0 |
| `vh.draw.blur` | 0.21.0 |
| `vh.draw.gradient` | 0.24.0 |
| `vh.draw.game_text` | 0.21.0 |
| `vh.draw.image_part` | 0.20.0 |
| `vh.draw.image_part_sdf` | 0.20.0 |
| `vh.font` | 0.16.0 |
| `vh.pixels` | 0.16.0 |
| `vh.screen` | 0.16.0 |
| `vh.layer_begin` | 0.21.0 |
| `vh.layer_end` | 0.21.0 |
| `vh.layer_free` | 0.21.0 |
| `vh.text_style` | 0.21.0 |
| `vh.game_atlas` | 0.20.0 |
| `vh.game_atlas_sdf` | 0.20.0 |
| `vh.game_atlas_glyph` | 0.20.0 |
| `vh.game_atlas_icon` | 0.20.0 |
| `vh.draw.clip` | 0.16.0 |
| `vh.draw.outline` | 0.16.0 |

## HUD messages, phone apps and the pause menu in Lua

| Function | Since |
| --- | --- |
| `vh.phone.show` | 0.24.0 |
| `vh.phone.hide` | 0.24.0 |
| `vh.phone.text` | 0.33.0 |
| `vh.phone.is_open` | 0.24.0 |
| `vh.phone.screen` | 0.24.0 |
| `vh.phone.home_apps` | 0.26.0 |
| `vh.phone.home_status` | 0.27.0 |
| `vh.phone.threads` | 0.29.2 |
| `vh.phone.messages` | 0.29.2 |
| `vh.phone.message_state` | 0.29.2 |
| `vh.phone.contacts` | 0.29.2 |
| `vh.phone.sims` | 0.29.2 |
| `vh.phone.sim_threads` | 0.29.2 |
| `vh.phone.reminders` | 0.30.0 |
| `vh.phone.wallpaper_set` | 0.27.0 |
| `vh.phone.wallpaper_restore` | 0.27.0 |
| `vh.phone.state` | 0.28.1 |
| `vh.phone.selected_app` | 0.26.0 |
| `vh.pause.row_add` | 0.28.1 |
| `vh.pause.row_remove` | 0.28.1 |
| `vh.pause.row_state` | 0.28.1 |
| `vh.pause.row_pass` | 0.29.2 |
| `vh.alert.open` | 0.29.2 |
| `vh.alert.update` | 0.29.2 |
| `vh.alert.poll` | 0.29.2 |
| `vh.alert.state` | 0.29.2 |
| `vh.alert.close` | 0.29.2 |
| `vh.phone_app_add` | 0.12.0 |
| `vh.phone_app_remove` | 0.12.0 |
| `vh.phone_app_shown` | 0.12.0 |
| `vh.phone_app_badge` | 0.33.0 |
| `vh.hud.objective` | 0.14.0 |
| `vh.hud.objective_clear` | 0.14.0 |
| `vh.hud.objective_text` | 0.14.0 |
| `vh.hud.hint` | 0.14.0 |
| `vh.hud.subtitle` | 0.14.0 |
| `vh.hud.tip` | 0.14.0 |
| `vh.hud.toast` | 0.14.0 |
| `vh.hud.prompt` | 0.14.0 |
| `vh.hud.pressed` | 0.14.0 |
| `vh.hud.choices` | 0.16.0 |
| `vh.hud.chosen` | 0.16.0 |
| `vh.hud.clear` | 0.14.0 |
| `vh.text_label` | 0.16.0 |
| `vh.text_label_clear` | 0.16.0 |
| `vh.text_label_get` | 0.16.0 |
| `vh.settings_tab_add` | 0.29.2 |
| `vh.settings_tab_remove` | 0.29.2 |
| `vh.settings_row_add` | 0.29.2 |
| `vh.settings_row_remove` | 0.29.2 |
| `vh.ui_picture_swap` | 0.21.0 |
| `vh.ui_picture_restore` | 0.21.0 |

## Modules, other mods and editing while the game runs

| Function | Since |
| --- | --- |
| `vh.import` | 0.12.0 |
| `vh.keep` | 0.12.0 |
| `vh.kept` | 0.12.0 |
| `vh.on_unload` | 0.16.0 |
| `vh.imports` | 0.16.0 |

## Map markers, weapons, clothes and story in a Lua mod

| Function | Since |
| --- | --- |
| `vh.marker_add` | 0.12.0 |
| `vh.marker_add_for` | 0.12.0 |
| `vh.marker_move` | 0.12.0 |
| `vh.marker_remove` | 0.12.0 |
| `vh.marker_name` | 0.12.0 |
| `vh.marker_sprite` | 0.18.0 |
| `vh.marker_colour` | 0.18.0 |
| `vh.marker_scale` | 0.18.0 |
| `vh.marker_info` | 0.18.0 |
| `vh.flow_state` | 0.12.0 |
| `vh.flow_active` | 0.12.0 |
| `vh.flow` | 0.12.0 |
| `vh.weapons` | 0.32.0 |
| `vh.find_weapon` | 0.32.0 |
| `vh.give_weapon` | 0.12.0 |
| `vh.wheel_item_add` | 0.29.2 |
| `vh.wheel_item_remove` | 0.29.2 |
| `vh.wheel_item_has` | 0.29.2 |
| `vh.ped_worn` | 0.28.1 |
| `vh.ped_worn_keys` | 0.29.2 |
| `vh.ped_worn_equip` | 0.29.2 |
| `vh.ped_worn_remove` | 0.28.1 |
| `vh.ped_worn_remove_categories` | 0.28.1 |
| `vh.ped_body` | 0.28.1 |
| `vh.ped_body_set` | 0.28.1 |
| `vh.timecycle_var` | 0.19.0 |
| `vh.timecycle_var_set` | 0.19.0 |
| `vh.timecycle_var_clear` | 0.19.0 |
| `vh.game_field` | 0.20.0 |
| `vh.game_field_set` | 0.20.0 |
| `vh.game_field_info` | 0.20.0 |
| `vh.camera_view_mode` | 0.29.2 |
| `vh.camera_view_mode_set` | 0.29.2 |
| `vh.weapon_stat` | 0.29.2 |
| `vh.weapon_stat_set` | 0.29.2 |
| `vh.weapon_stat_clear` | 0.29.2 |
| `vh.ped_ammo` | 0.29.2 |
| `vh.ped_ammo_set` | 0.29.2 |
| `vh.money` | 0.38.0 |
| `vh.money_add` | 0.38.0 |
| `vh.item_info_add` | 0.29.2 |
| `vh.item_info_remove` | 0.29.2 |
| `vh.item_info_has` | 0.29.2 |
| `vh.award_add` | 0.29.2 |
| `vh.award_remove` | 0.29.2 |
| `vh.award_has` | 0.29.2 |
| `vh.item_price_add` | 0.29.2 |
| `vh.item_price_remove` | 0.29.2 |
| `vh.item_price_has` | 0.29.2 |
| `vh.picture_dictionary` | 0.21.0 |
| `vh.map_sprite` | 0.21.0 |
| `vh.map_sprite_swap` | 0.21.0 |
| `vh.map_sprite_restore` | 0.21.0 |
| `vh.item_count` | 0.19.0 |
| `vh.wardrobe` | 0.30.0 |
| `vh.item_award` | 0.19.0 |
| `vh.shop_items` | 0.19.0 |
| `vh.shop_item_add` | 0.19.0 |
| `vh.shop_item_remove` | 0.19.0 |
| `vh.shop_clear` | 0.19.0 |
| `vh.stream_files` | 0.19.0 |
| `vh.missions` | 0.16.0 |

## Windows with buttons and sliders in a Lua mod

| Function | Since |
| --- | --- |
| `vh.ui.window` | 0.12.0 |
| `vh.ui.focus` | 0.12.0 |
| `vh.ui.label` | 0.12.0 |
| `vh.ui.button` | 0.12.0 |
| `vh.ui.checkbox` | 0.12.0 |
| `vh.ui.slider` | 0.12.0 |
| `vh.ui.text_input` | 0.12.0 |
| `vh.ui.list` | 0.12.0 |
| `vh.ui.separator` | 0.16.0 |
| `vh.ui.same_line` | 0.16.0 |
| `vh.ui.push_color` | 0.16.0 |
| `vh.ui.pop_color` | 0.16.0 |

## Animations, bones and sound in a Lua mod

| Function | Since |
| --- | --- |
| `vh.audio.play` | 0.14.0 |
| `vh.audio.play_at` | 0.14.0 |
| `vh.audio.stop` | 0.14.0 |
| `vh.audio.volume` | 0.14.0 |
| `vh.bone_rotation` | 0.20.0 |
| `vh.bone_rotation_clear` | 0.20.0 |
| `vh.bone_transform` | 0.28.1 |
| `vh.bone_transform_clear` | 0.28.1 |
| `vh.bones` | 0.32.0 |
| `vh.radio.add` | 0.31.0 |
| `vh.radio.remove` | 0.31.0 |
| `vh.radio.icon` | 0.31.0 |
| `vh.radio.tune` | 0.31.0 |
| `vh.radio.now` | 0.31.0 |
| `vh.anim_scene.make` | 0.30.0 |
| `vh.anim_scene.release` | 0.30.0 |
| `vh.anim_scene.bind` | 0.30.0 |
| `vh.anim_scene.start` | 0.30.0 |
| `vh.anim_scene.enter` | 0.30.0 |
| `vh.anim_scene.state` | 0.30.0 |
| `vh.anim_scene.list` | 0.30.0 |
| `vh.anim_scene.has` | 0.30.0 |
| `vh.anim_scene.set_bool` | 0.30.0 |
| `vh.anim_scene.set_int` | 0.30.0 |
| `vh.anim_scene.set_float` | 0.30.0 |
| `vh.anim_scene.set_hash` | 0.30.0 |
| `vh.anim_scene.get_bool` | 0.30.0 |
| `vh.anim_scene.get_int` | 0.30.0 |
| `vh.anim_scene.get_float` | 0.30.0 |
| `vh.anim_scene.get_hash` | 0.30.0 |
| `vh.audio.playing` | 0.16.0 |
| `vh.audio.move` | 0.16.0 |
| `vh.anim.exists` | 0.16.0 |
| `vh.anim.request` | 0.16.0 |
| `vh.anim.loaded` | 0.16.0 |
| `vh.anim.release` | 0.16.0 |
| `vh.anim.play` | 0.16.0 |
| `vh.anim.stop` | 0.16.0 |
| `vh.anim.playing` | 0.16.0 |

## Related research

- [API overview](index.md)
- [C++ exports](cpp.md)
- [Provider signals](../javimap/signals.md)
