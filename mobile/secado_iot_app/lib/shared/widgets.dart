import 'package:flutter/material.dart';

import '../core/theme/app_theme.dart';
import '../data/models/telemetry.dart';

String display(Object? value, [String unit = '']) => value == null
    ? 'No disponible'
    : '${value is double ? value.toStringAsFixed(1) : value}$unit';

String localTime(DateTime? time) =>
    time == null ? 'No disponible' : time.toLocal().toString().split('.').first;

class Panel extends StatelessWidget {
  final String title;
  final Widget child;
  const Panel({super.key, required this.title, required this.child});
  @override
  Widget build(BuildContext context) => Card(
        elevation: 0,
        margin: const EdgeInsets.only(bottom: 16),
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(22),
          side: const BorderSide(color: Color(0xFFE4E4D9)),
        ),
        child: Padding(
          padding: const EdgeInsets.all(20),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                title,
                style: Theme.of(context)
                    .textTheme
                    .titleMedium
                    ?.copyWith(fontWeight: FontWeight.bold),
              ),
              const SizedBox(height: 16),
              child,
            ],
          ),
        ),
      );
}

class Notice extends StatelessWidget {
  final String text;
  final bool warning;
  const Notice(this.text, {super.key, this.warning = false});
  @override
  Widget build(BuildContext context) => Container(
        width: double.infinity,
        margin: const EdgeInsets.only(bottom: 16),
        padding: const EdgeInsets.all(16),
        decoration: BoxDecoration(
          color: warning ? const Color(0xFFFFE9D6) : const Color(0xFFE3EDE5),
          borderRadius: BorderRadius.circular(16),
        ),
        child: Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Icon(
              warning ? Icons.warning_amber_rounded : Icons.info_outline,
              color: warning ? Colors.deepOrange.shade800 : AppTheme.forest,
            ),
            const SizedBox(width: 12),
            Expanded(child: Text(text)),
          ],
        ),
      );
}

class Metric extends StatelessWidget {
  final String label, value;
  final IconData icon;
  final bool critical;
  const Metric(
    this.label,
    this.value,
    this.icon, {
    super.key,
    this.critical = false,
  });
  @override
  Widget build(BuildContext context) => Container(
        padding: const EdgeInsets.all(18),
        decoration: BoxDecoration(
          color: critical ? const Color(0xFFFFE3DD) : Colors.white,
          borderRadius: BorderRadius.circular(20),
          border: Border.all(color: const Color(0xFFE4E4D9)),
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Icon(icon, color: critical ? Colors.red.shade800 : AppTheme.coffee),
            const SizedBox(height: 14),
            Text(
              value,
              style: Theme.of(context).textTheme.headlineSmall?.copyWith(
                    color: critical ? Colors.red.shade800 : AppTheme.forest,
                    fontWeight: FontWeight.w700,
                  ),
            ),
            const SizedBox(height: 6),
            Text(label),
          ],
        ),
      );
}

Widget detailRow(String name, Object? value) => Padding(
      padding: const EdgeInsets.symmetric(vertical: 7),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Expanded(child: Text(name)),
          const SizedBox(width: 12),
          Flexible(
            child: Text(
              display(value),
              textAlign: TextAlign.end,
              style: const TextStyle(fontWeight: FontWeight.w600),
            ),
          ),
        ],
      ),
    );

class ChartLegend extends StatelessWidget {
  final Color color;
  final String label;
  const ChartLegend({super.key, required this.color, required this.label});

  @override
  Widget build(BuildContext context) {
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        Container(
          width: 12,
          height: 12,
          decoration: BoxDecoration(
            color: color,
            shape: BoxShape.circle,
          ),
        ),
        const SizedBox(width: 6),
        Text(
          label,
          style: TextStyle(fontSize: 12, color: color, fontWeight: FontWeight.w600),
        ),
      ],
    );
  }
}

class TimeChart extends StatelessWidget {
  final List<Telemetry> rows;
  final List<double? Function(Telemetry)> values;
  final List<Color> colors;
  final List<String> labels;
  final String unit;

  const TimeChart({
    super.key,
    required this.rows,
    required this.values,
    required this.colors,
    required this.labels,
    this.unit = '',
  });

  @override
  Widget build(BuildContext context) {
    final all = rows
        .expand((r) => values.map((v) => v(r)))
        .whereType<double>()
        .toList();

    if (all.isEmpty) return const Text('Sin valores disponibles para graficar');

    final rawMin = all.reduce((a, b) => a < b ? a : b);
    final rawMax = all.reduce((a, b) => a > b ? a : b);

    final double low;
    final double high;
    final diff = rawMax - rawMin;
    if (diff < 1.0) {
      low = (rawMin - 0.8).floorToDouble();
      high = (rawMax + 0.8).ceilToDouble();
    } else {
      final padding = diff * 0.12;
      low = (rawMin - padding);
      high = (rawMax + padding);
    }

    return Column(
      children: [
        Row(
          mainAxisAlignment: MainAxisAlignment.spaceBetween,
          children: [
            Text(
              '${high.toStringAsFixed(1)} $unit',
              style: const TextStyle(fontSize: 11, fontWeight: FontWeight.bold, color: Colors.black54),
            ),
            Text(
              'Rango dinámico: ${(high - low).toStringAsFixed(1)} $unit',
              style: const TextStyle(fontSize: 11, color: Colors.black38),
            ),
          ],
        ),
        const SizedBox(height: 6),
        Container(
          height: 180,
          width: double.infinity,
          decoration: BoxDecoration(
            color: const Color(0xFFFAFAFA),
            borderRadius: BorderRadius.circular(12),
            border: Border.all(color: const Color(0xFFE8E8E0)),
          ),
          child: CustomPaint(
            painter: DynamicTimePainter(rows, values, colors, low, high),
          ),
        ),
        const SizedBox(height: 6),
        Row(
          mainAxisAlignment: MainAxisAlignment.spaceBetween,
          children: [
            Text(
              '${low.toStringAsFixed(1)} $unit',
              style: const TextStyle(fontSize: 11, fontWeight: FontWeight.bold, color: Colors.black54),
            ),
            Text(
              '${rows.length} muestras con marcadores',
              style: const TextStyle(fontSize: 11, color: Colors.black45),
            ),
          ],
        ),
        const SizedBox(height: 2),
        Row(
          mainAxisAlignment: MainAxisAlignment.spaceBetween,
          children: [
            Text(
              localTime(rows.first.timestamp).split(' ').last,
              style: const TextStyle(fontSize: 10, color: Colors.black38, fontFamily: 'monospace'),
            ),
            Text(
              localTime(rows.last.timestamp).split(' ').last,
              style: const TextStyle(fontSize: 10, color: Colors.black38, fontFamily: 'monospace'),
            ),
          ],
        ),
      ],
    );
  }
}

class DynamicTimePainter extends CustomPainter {
  final List<Telemetry> rows;
  final List<double? Function(Telemetry)> values;
  final List<Color> colors;
  final double low, high;

  DynamicTimePainter(this.rows, this.values, this.colors, this.low, this.high);

  @override
  void paint(Canvas canvas, Size size) {
    final range = (high - low).abs() < 0.001 ? 1.0 : (high - low);

    final gridPaint = Paint()
      ..color = const Color(0xFFEBEBEB)
      ..strokeWidth = 1;
    for (var i = 0; i < 5; i++) {
      final y = size.height * i / 4;
      canvas.drawLine(Offset(0, y), Offset(size.width, y), gridPaint);
    }

    final start = rows.first.timestamp.millisecondsSinceEpoch;
    final end = rows.last.timestamp.millisecondsSinceEpoch;
    final rawSpan = end - start;
    final span = rawSpan > 0 ? rawSpan : 1;

    for (var series = 0; series < values.length; series++) {
      final linePaint = Paint()
        ..color = colors[series]
        ..strokeWidth = 2.2
        ..style = PaintingStyle.stroke
        ..strokeCap = StrokeCap.round
        ..strokeJoin = StrokeJoin.round;

      final markerFill = Paint()
        ..color = colors[series]
        ..style = PaintingStyle.fill;

      final markerBorder = Paint()
        ..color = Colors.white
        ..strokeWidth = 1.5
        ..style = PaintingStyle.stroke;

      Offset? previous;
      Telemetry? last;

      for (var rIdx = 0; rIdx < rows.length; rIdx++) {
        final row = rows[rIdx];
        final value = values[series](row);
        if (value == null) {
          previous = null;
          last = null;
          continue;
        }

        final double x;
        if (rawSpan > 0) {
          x = (row.timestamp.millisecondsSinceEpoch - start) / span * (size.width - 24) + 12;
        } else if (rows.length > 1) {
          x = rIdx / (rows.length - 1) * (size.width - 24) + 12;
        } else {
          x = size.width / 2;
        }

        final y = size.height * (1.0 - (value - low) / range).clamp(0.0, 1.0);
        final point = Offset(x, y);

        if (previous != null &&
            last != null &&
            row.timestamp.difference(last.timestamp) <= const Duration(seconds: 15)) {
          canvas.drawLine(previous, point, linePaint);
        }

        canvas.drawCircle(point, 3.5, markerFill);
        canvas.drawCircle(point, 3.5, markerBorder);

        previous = point;
        last = row;
      }

      if (previous != null) {
        final haloPaint = Paint()
          ..color = colors[series].withValues(alpha: 0.3)
          ..style = PaintingStyle.fill;
        canvas.drawCircle(previous, 7.0, haloPaint);
        canvas.drawCircle(previous, 4.0, markerFill);
      }
    }
  }

  @override
  bool shouldRepaint(covariant DynamicTimePainter oldDelegate) => true;
}
