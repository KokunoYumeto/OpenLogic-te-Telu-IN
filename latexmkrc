# పూర్తి పాఠం, పాఠ్యపుస్తకాలు, భాగాలకు latexmk అమరికలు
$pdf_mode = 5;

# PDF పేరుకు భాషను చేర్చండి: open-logic-complete-te.pdf
$jobname = '%A-te';

# పాఠ్యపుస్తకాల పదకోశం
add_cus_dep('glo','gls',0,'olgloss');
sub olgloss {
  my ($base)=@_;
  return system('makeindex','-s',"$base.ist",'-t',"$base.glg",'-o',"$base.gls","$base.glo");
}
