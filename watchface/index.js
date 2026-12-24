import { createWidget, widget, align, prop, show_level, data_type, anim_status } from '@zos/ui';

const HOUR_DIGITS = Array.from({ length: 10 }, (_, i) => `time_h_${i}.png`);
const MIN_DIGITS = Array.from({ length: 10 }, (_, i) => `time_m_${i}.png`);
const AOD_HOUR_DIGITS = Array.from({ length: 10 }, (_, i) => `aod_h_${i}.png`);
const AOD_MIN_DIGITS = Array.from({ length: 10 }, (_, i) => `aod_m_${i}.png`);
const NUM_WHITE = Array.from({ length: 10 }, (_, i) => `num_w_${i}.png`);
const NUM_AOD = Array.from({ length: 10 }, (_, i) => `num_aod_${i}.png`);
const WEEK_IMAGES = Array.from({ length: 7 }, (_, i) => `week_${i}.png`);
const WEATHER_IMAGES = Array.from({ length: 29 }, (_, i) => `weather_${i}.png`);

WatchFace({
  onInit() {
    this.earthAnim = null;
  },

  build() {
    this.buildNormal();
    this.buildAOD();
  },

  buildNormal() {
    const NORMAL = show_level.ONLY_NORMAL;

    // 1. Deep Space Starfield & Orbital Background
    createWidget(widget.IMG, {
      x: 0,
      y: 0,
      w: 480,
      h: 480,
      src: 'bg.png',
      show_level: NORMAL
    });

    // 2. Left Orbital Arc: Battery Progress (#00E676)
    createWidget(widget.ARC_PROGRESS, {
      center_x: 240,
      center_y: 240,
      radius: 223,
      start_angle: -142,
      end_angle: -38,
      color: 0x00e676,
      line_width: 6,
      corner_flag: 1,
      type: data_type.BATTERY,
      show_level: NORMAL
    });

    // 3. Right Orbital Arc: Steps Progress (#44E0FF)
    createWidget(widget.ARC_PROGRESS, {
      center_x: 240,
      center_y: 240,
      radius: 223,
      start_angle: 142,
      end_angle: 38,
      color: 0x44e0ff,
      line_width: 6,
      corner_flag: 1,
      type: data_type.STEP,
      show_level: NORMAL
    });

    // 4. Centerpiece: Max-size 320x320 Photorealistic Rotating Earth (250px sphere) + Larger 3D Moon
    //    48 seamless frames @ 3 FPS = 16.0 seconds per full 360-degree rotation
    this.earthAnim = createWidget(widget.IMG_ANIM, {
      anim_path: 'anim',
      anim_prefix: 'earth',
      anim_ext: 'png',
      anim_fps: 3,
      anim_size: 48,
      repeat_count: 0,
      anim_repeat: true,
      anim_status: anim_status.START,
      x: 80,
      y: 80,
      show_level: NORMAL
    });

    createWidget(widget.WIDGET_DELEGATE, {
      resume_call: () => {
        try {
          if (this.earthAnim) {
            this.earthAnim.setProperty(prop.ANIM_STATUS, anim_status.START);
          }
        } catch (e) {}
      }
    });

    // 5. Top Row: Weekday + Date + Weather Icon + Temperature (y=32)
    createWidget(widget.IMG_WEEK, {
      x: 148,
      y: 32,
      week_en: WEEK_IMAGES,
      week_tc: WEEK_IMAGES,
      week_sc: WEEK_IMAGES,
      show_level: NORMAL
    });

    createWidget(widget.IMG_DATE, {
      day_startX: 202,
      day_startY: 32,
      day_en_array: NUM_WHITE,
      day_sc_array: NUM_WHITE,
      day_tc_array: NUM_WHITE,
      day_zero: 1,
      day_follow: 0,
      day_space: 0,
      day_is_character: false,
      day_unit_en: 'sym_w_dot.png',
      day_unit_sc: 'sym_w_dot.png',
      day_unit_tc: 'sym_w_dot.png',
      month_startX: 234,
      month_startY: 32,
      month_en_array: NUM_WHITE,
      month_sc_array: NUM_WHITE,
      month_tc_array: NUM_WHITE,
      month_zero: 1,
      month_follow: 0,
      month_space: 0,
      month_is_character: false,
      show_level: NORMAL
    });

    createWidget(widget.IMG_LEVEL, {
      x: 268,
      y: 31,
      image_array: WEATHER_IMAGES,
      image_length: WEATHER_IMAGES.length,
      type: data_type.WEATHER_CURRENT,
      show_level: NORMAL
    });

    createWidget(widget.TEXT_IMG, {
      x: 294,
      y: 32,
      w: 60,
      h: 20,
      font_array: NUM_WHITE,
      negative_image: 'sym_w_dash.png',
      unit_en: 'sym_w_deg.png',
      unit_sc: 'sym_w_deg.png',
      unit_tc: 'sym_w_deg.png',
      align_h: align.LEFT,
      h_space: 0,
      type: data_type.WEATHER_CURRENT,
      show_level: NORMAL
    });

    // 6. Hero Digital Time (HH:MM) cleanly above Earth (y=56..108)
    createWidget(widget.IMG_TIME, {
      hour_zero: 1,
      hour_startX: 162,
      hour_startY: 56,
      hour_array: HOUR_DIGITS,
      hour_space: 0,
      hour_align: align.LEFT,

      minute_zero: 1,
      minute_startX: 250,
      minute_startY: 56,
      minute_array: MIN_DIGITS,
      minute_space: 0,
      minute_align: align.LEFT,

      show_level: NORMAL
    });

    createWidget(widget.IMG, {
      x: 232,
      y: 56,
      w: 16,
      h: 52,
      src: 'time_colon.png',
      show_level: NORMAL
    });

    // 7. Bottom Telemetry Bar cleanly below Earth (y=374..418)
    createWidget(widget.IMG, {
      x: 146,
      y: 374,
      w: 20,
      h: 20,
      src: 'icon_hr.png',
      show_level: NORMAL
    });

    createWidget(widget.TEXT_IMG, {
      x: 116,
      y: 398,
      w: 80,
      h: 20,
      font_array: NUM_WHITE,
      invalid_image: 'sym_w_dash.png',
      align_h: align.CENTER_H,
      h_space: 0,
      type: data_type.HEART,
      show_level: NORMAL
    });

    createWidget(widget.IMG, {
      x: 230,
      y: 374,
      w: 20,
      h: 20,
      src: 'icon_steps.png',
      show_level: NORMAL
    });

    createWidget(widget.TEXT_IMG, {
      x: 190,
      y: 398,
      w: 100,
      h: 20,
      font_array: NUM_WHITE,
      align_h: align.CENTER_H,
      h_space: 0,
      type: data_type.STEP,
      show_level: NORMAL
    });

    createWidget(widget.IMG, {
      x: 314,
      y: 374,
      w: 20,
      h: 20,
      src: 'icon_batt.png',
      show_level: NORMAL
    });

    createWidget(widget.TEXT_IMG, {
      x: 284,
      y: 398,
      w: 80,
      h: 20,
      font_array: NUM_WHITE,
      unit_en: 'sym_w_pct.png',
      unit_sc: 'sym_w_pct.png',
      unit_tc: 'sym_w_pct.png',
      align_h: align.CENTER_H,
      h_space: 0,
      type: data_type.BATTERY,
      show_level: NORMAL
    });
  },

  buildAOD() {
    const AOD = show_level.ONLY_AOD;

    // Matching 250px crescent + wireframe Earth at center (240, 240)
    createWidget(widget.IMG, {
      x: 80,
      y: 80,
      w: 320,
      h: 320,
      src: 'aod_earth.png',
      show_level: AOD
    });

    createWidget(widget.IMG_TIME, {
      hour_zero: 1,
      hour_startX: 162,
      hour_startY: 56,
      hour_array: AOD_HOUR_DIGITS,
      hour_space: 0,
      hour_align: align.LEFT,

      minute_zero: 1,
      minute_startX: 250,
      minute_startY: 56,
      minute_array: AOD_MIN_DIGITS,
      minute_space: 0,
      minute_align: align.LEFT,

      show_level: AOD
    });

    createWidget(widget.IMG, {
      x: 232,
      y: 56,
      w: 16,
      h: 52,
      src: 'aod_colon.png',
      show_level: AOD
    });

    createWidget(widget.IMG_DATE, {
      day_startX: 212,
      day_startY: 384,
      day_en_array: NUM_AOD,
      day_sc_array: NUM_AOD,
      day_tc_array: NUM_AOD,
      day_zero: 1,
      day_follow: 0,
      day_space: 0,
      day_is_character: false,
      day_unit_en: 'sym_aod_dot.png',
      day_unit_sc: 'sym_aod_dot.png',
      day_unit_tc: 'sym_aod_dot.png',
      month_startX: 242,
      month_startY: 384,
      month_en_array: NUM_AOD,
      month_sc_array: NUM_AOD,
      month_tc_array: NUM_AOD,
      month_zero: 1,
      month_follow: 0,
      month_space: 0,
      month_is_character: false,
      show_level: AOD
    });

    createWidget(widget.TEXT_IMG, {
      x: 190,
      y: 408,
      w: 100,
      h: 18,
      font_array: NUM_AOD,
      unit_en: 'sym_aod_pct.png',
      unit_sc: 'sym_aod_pct.png',
      unit_tc: 'sym_aod_pct.png',
      align_h: align.CENTER_H,
      h_space: 0,
      type: data_type.BATTERY,
      show_level: AOD
    });
  },

  onDestroy() {}
});
